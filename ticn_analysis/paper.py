"""Shared paper workflow used by both the CLI and the explanatory notebook."""

from pathlib import Path

import numpy as np
import pandas as pd

from .fitting import fit_lattice_parameters, fit_polynomial
from .io import DEFAULT_LOG_ROOT, make_csv_from_log, summarize_samples
from .plotting import FRACTIONS, LABELS, plot_coefficients, plot_lattice, plot_schedule
from .provenance import write_manifest

DATA = Path(__file__).parent / "data"


def coefficient_tables(
    fits: pd.DataFrame, degree: int, legacy_rounding: bool
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Convert SI-like fit columns to the historical figure table units."""
    selected = fits.loc[fits.degree == degree]
    table = pd.DataFrame(
        dict(system=selected.system, a_0=selected.a0_nm, a_1=selected.a1_nm_per_K * 1e6)
    )
    if degree == 1:
        table["alpha"] = selected.alpha_average_per_K * 1e6
    else:
        table["a_2"] = selected.a2_nm_per_K2 * 1e9
    if legacy_rounding:
        numeric = table.columns.drop("system")
        table[numeric] = table[numeric].round(4)
    fractions = {**FRACTIONS, "Exp. TiC": 1.0, "Exp. TiN": 0.0}
    table["System"] = table.system.map(fractions)
    if table.System.isna().any():
        raise ValueError(
            "Paper plots require the five archived compositions or experimental TiC/TiN"
        )
    experimental = table.system.str.startswith("Exp.")
    columns = ["System"] + [c for c in table.columns if c not in ("System", "system")]
    return table.loc[~experimental, columns].reset_index(drop=True), table.loc[
        experimental, columns
    ].reset_index(drop=True)


def generate_paper_figures(
    output: str | Path, log_root: str | Path = DEFAULT_LOG_ROOT, legacy_rounding: bool = False
) -> dict[str, pd.DataFrame]:
    """Generate Figures 1b, 5–7 using whole plateaus and fitted references.

    Simulation error bars retain historical std/sqrt(n), which assumes
    independent samples and is not a correlation-corrected uncertainty.
    """
    output, log_root = Path(output), Path(log_root)
    output.mkdir(parents=True, exist_ok=True)
    samples = make_csv_from_log(output / "samples.csv", log_root)
    summary = summarize_samples(samples, window_ps=0)
    if set(summary.system) != set(FRACTIONS):
        raise ValueError("Paper figures require exactly the five archived TiCN compositions")
    summary["temp_error"] = summary.temp_std / np.sqrt(summary.sample_count)
    summary["latt_error"] = summary.latt_std / np.sqrt(summary.sample_count)
    experimental = pd.read_csv(DATA / "experimental.csv").rename(
        columns={
            "temperature_K": "temp_mean",
            "lattice_angstrom": "latt_mean",
            "std_angstrom": "latt_std",
        }
    )
    experimental["temp_std"] = experimental["temp_error"] = 1.0
    experimental["latt_error"] = experimental.latt_std
    combined = pd.concat([summary, experimental], ignore_index=True)
    combined["System"] = combined.system.map(LABELS).fillna(combined.system)
    experimental["System"] = experimental.system
    fits = fit_lattice_parameters(combined, reference="fitted", legacy_rounding=legacy_rounding)
    linear, linear_exp = coefficient_tables(fits, 1, legacy_rounding)
    quadratic, quadratic_exp = coefficient_tables(fits, 2, legacy_rounding)
    tables = dict(
        summary_data=combined,
        df_exp_data=experimental,
        fits=fits,
        linear_df=linear,
        linear_exp_df=linear_exp,
        quadratic_df=quadratic,
        quadratic_exp_df=quadratic_exp,
    )
    composition_fits = []
    for model, table in [("linear", linear), ("quadratic", quadratic)]:
        for column in table.columns.drop("System"):
            intercept, slope = np.polynomial.polynomial.polyfit(table.System, table[column], 1)
            composition_fits.append(
                dict(model=model, coefficient=column, intercept=intercept, slope=slope)
            )
    tables["composition_fits"] = pd.DataFrame(composition_fits)
    # Covariance propagation uses the unrounded model even in legacy display mode.
    uncertainties = []
    for system, group in combined.groupby("system"):
        for degree in (1, 2):
            fit = fit_polynomial(
                group.temp_mean.to_numpy(), group.latt_mean.to_numpy() / 10, degree
            )
            uncertainties.append(
                dict(
                    system=system,
                    degree=degree,
                    a300_standard_error_nm=fit.prediction_error(300),
                    alpha_standard_error_per_K=fit.alpha_error() if degree == 1 else np.nan,
                )
            )
    tables["fit_uncertainties"] = pd.DataFrame(uncertainties)
    for name, table in tables.items():
        table.to_csv(output / f"{name}.csv", index=False)
    literature = pd.read_csv(DATA / "literature.csv")
    plot_schedule(output)
    plot_lattice(combined, fits, output)
    plot_coefficients(linear, linear_exp, literature, "linear", output, tables["composition_fits"])
    plot_coefficients(
        quadratic, quadratic_exp, literature, "quadratic", output, tables["composition_fits"]
    )
    report = (
        "Whole-plateau means; fitted 300 K reference.\n"
        f"Legacy intermediate rounding: {legacy_rounding}\n"
        "MD error bars: std/sqrt(n), without autocorrelation correction.\n"
        "Fit covariance: unweighted residual variance, conditional on model assumptions.\n"
        "Figures 1a and 2–4 require unavailable structure/diffraction data.\n\n"
    )
    report += "\n\n".join(
        name + "\n" + table.to_string(index=False)
        for name, table in tables.items()
        if name != "summary_data"
    )
    (output / "analysis_report.txt").write_text(report + "\n", encoding="utf-8")
    write_manifest(
        output,
        list(log_root.glob("*/temp_v1.log")) + list(DATA.glob("*.csv")),
        dict(
            workflow="paper",
            window_ps=0,
            timestep_ps=0.001,
            cells_per_axis=8,
            max_temperature=2500,
            reference="fitted",
            legacy_rounding=legacy_rounding,
        ),
    )
    return tables
