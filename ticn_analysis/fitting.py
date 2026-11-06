"""Polynomial fits and covariance propagation, with explicit physical units."""

from dataclasses import dataclass
from typing import Literal, overload

import numpy as np
import pandas as pd

from .io import validate_numeric_table


@dataclass(frozen=True)
class PolynomialFit:
    """Ascending coefficients (nm/K**i) and their covariance matrix."""

    coefficients: np.ndarray
    covariance: np.ndarray
    r_squared: float

    @overload
    def predict(self, temperature: float) -> float: ...

    @overload
    def predict(self, temperature: np.ndarray) -> np.ndarray: ...

    def predict(self, temperature: np.ndarray | float) -> np.ndarray | float:
        result = np.polynomial.polynomial.polyval(temperature, self.coefficients)
        return float(result) if np.ndim(temperature) == 0 else result

    def prediction_error(self, temperature: float) -> float:
        """Standard error of the fitted mean, excluding new-observation noise."""
        if not np.isfinite(temperature):
            raise ValueError("Prediction temperature must be finite")
        gradient = np.power(temperature, np.arange(len(self.coefficients)))
        return float(np.sqrt(max(0.0, gradient @ self.covariance @ gradient)))

    def alpha_error(self, reference_temperature: float = 300) -> float:
        """Error of slope / fitted reference for a linear fit only."""
        if len(self.coefficients) != 2:
            raise ValueError("Average alpha uncertainty requires a linear fit")
        if not np.isfinite(reference_temperature):
            raise ValueError("Reference temperature must be finite")
        reference = float(self.predict(reference_temperature))
        if reference <= 0:
            raise ValueError("Fitted reference lattice parameter must be positive")
        slope = self.coefficients[1]
        gradient = np.array(
            [-slope / reference**2, 1 / reference - reference_temperature * slope / reference**2]
        )
        return float(np.sqrt(max(0.0, gradient @ self.covariance @ gradient)))


def fit_polynomial(temperature: np.ndarray, lattice_nm: np.ndarray, degree: int) -> PolynomialFit:
    """Unweighted least squares; covariance uses residual variance (n-p)."""
    x, y = np.asarray(temperature, dtype=float), np.asarray(lattice_nm, dtype=float)
    if degree not in (1, 2):
        raise ValueError("Only linear and quadratic fits are supported")
    if (
        x.ndim != 1
        or y.shape != x.shape
        or len(x) <= degree + 1
        or not np.isfinite(x).all()
        or not np.isfinite(y).all()
    ):
        raise ValueError(
            "Fits require finite paired vectors and positive residual degrees of freedom"
        )
    if len(np.unique(x)) < degree + 1:
        raise ValueError("Insufficient distinct temperatures for requested fit")
    if (x <= 0).any() or (y <= 0).any():
        raise ValueError("Temperatures and lattice parameters must be positive")
    # Center and scale before solving; transform coefficients and covariance back to K.
    center, scale = x.mean(), np.ptp(x)
    z = (x - center) / scale
    design = np.polynomial.polynomial.polyvander(z, degree)
    coefficients, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    if rank != degree + 1:
        raise ValueError("Rank-deficient polynomial fit")
    residual = y - design @ coefficients
    variance = residual @ residual / (len(x) - degree - 1)
    covariance = np.linalg.inv(design.T @ design) * variance
    transform = np.zeros((degree + 1, degree + 1))
    substitution = np.polynomial.Polynomial([-center / scale, 1 / scale])
    for power in range(degree + 1):
        terms = (substitution**power).coef
        transform[: len(terms), power] = terms
    total = np.sum((y - y.mean()) ** 2)
    return PolynomialFit(
        transform @ coefficients,
        transform @ covariance @ transform.T,
        float(1 - residual @ residual / total) if total else float("nan"),
    )


def fit_lattice_parameters(
    summary: pd.DataFrame,
    reference: Literal["measured", "fitted"] = "measured",
    legacy_rounding: bool = False,
) -> pd.DataFrame:
    """Fit each system; measured reference requires exactly one 300 K plateau.

    Legacy rounding affects only alpha's fitted reference, to reproduce the
    historical publication convention. All coefficients remain full precision.
    """
    if reference not in ("measured", "fitted"):
        raise ValueError("Reference must be measured or fitted")
    if legacy_rounding and reference != "fitted":
        raise ValueError("Legacy rounding requires the fitted reference policy")
    columns = ["temp_mean", "latt_mean"] + (["block"] if reference == "measured" else [])
    validate_numeric_table(summary, columns)
    records = []
    for system, group in summary.groupby("system", sort=True):
        if len(group) < 4:
            raise ValueError(f"{system}: at least four plateaus are required for both fits")
        measured = None
        if reference == "measured":
            rows = group.loc[group["block"] == 300, "latt_mean"]
            if len(rows) != 1:
                raise ValueError(f"{system}: exactly one 300 K reference plateau is required")
            measured = float(rows.iloc[0]) / 10
        for degree in (1, 2):
            fit = fit_polynomial(
                group["temp_mean"].to_numpy(), group["latt_mean"].to_numpy() / 10, degree
            )
            ref = measured if measured is not None else float(fit.predict(300))
            if legacy_rounding:
                ref = round(ref, 4)
            if ref <= 0:
                raise ValueError(f"{system}: reference lattice parameter must be positive")
            c = fit.coefficients
            records.append(
                dict(
                    system=system,
                    degree=degree,
                    a0_nm=c[0],
                    a1_nm_per_K=c[1],
                    a2_nm_per_K2=c[2] if degree == 2 else 0.0,
                    r_squared=fit.r_squared,
                    a300_nm=ref,
                    alpha_average_per_K=c[1] / ref if degree == 1 else np.nan,
                )
            )
    return pd.DataFrame(records)
