"""Figure rendering; numerical analysis is supplied as explicit arguments."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

LABELS = {
    "A-Ti(C1.0,N0.0)": "TiC",
    "B-Ti(C0.75,N0.25)": r"TiC$_{0.75}$N$_{0.25}$",
    "C-Ti(C0.5,N0.5)": r"TiC$_{0.5}$N$_{0.5}$",
    "D-Ti(C0.25,N0.75)": r"TiC$_{0.25}$N$_{0.75}$",
    "E-Ti(C0.0,N1.0)": "TiN",
}
FRACTIONS = dict(zip(LABELS, [1.0, 0.75, 0.5, 0.25, 0.0], strict=True))


def save_figure(fig: plt.Figure, output: Path, stem: str) -> None:
    """Save both supported formats and release the figure on success or failure."""
    try:
        fig.tight_layout()
        for extension in ("png", "pdf"):
            fig.savefig(output / f"{stem}.{extension}", dpi=250, bbox_inches="tight")
    finally:
        plt.close(fig)


def plot_schedule(output: Path) -> None:
    steps, temperatures = [0, 50000, 100000], [300, 300, 300]
    for temperature in range(400, 2501, 100):
        steps.extend([steps[-1] + 50000, steps[-1] + 100000])
        temperatures.extend([temperature, temperature])
    fig, ax = plt.subplots(figsize=(4, 3))
    ax.plot(np.asarray(steps) * 0.001, temperatures)
    ax.set(xlabel="Simulation time (ps)", ylabel="Temperature (K)")
    save_figure(fig, output, "figure_01b_heating_schedule")


def plot_lattice(summary: pd.DataFrame, fits: pd.DataFrame, output: Path) -> None:
    fig, ax = plt.subplots(figsize=(7, 5))
    for system, group in summary.groupby("system", sort=True):
        points = ax.errorbar(
            group.temp_mean,
            group.latt_mean,
            xerr=group.temp_error,
            yerr=group.latt_error,
            fmt="o",
            markersize=3,
            label=LABELS.get(system, system),
        )
        temperature = np.linspace(group.temp_mean.min(), group.temp_mean.max(), 300)
        for row in fits.loc[fits.system == system].itertuples():
            prediction = (
                np.polynomial.polynomial.polyval(
                    temperature, [row.a0_nm, row.a1_nm_per_K, row.a2_nm_per_K2]
                )
                * 10
            )
            ax.plot(
                temperature,
                prediction,
                "-" if row.degree == 1 else ":",
                color=points.lines[0].get_color(),
                linewidth=1,
            )
    ax.set(xlabel="Temperature (K)", ylabel="Lattice parameter (Å)")
    systems = ax.legend(fontsize=8, loc="upper left")
    ax.add_artist(systems)
    ax.legend(
        handles=[
            Line2D([], [], color="black", linestyle=style, label=label)
            for style, label in [("-", "Linear"), (":", "Quadratic")]
        ],
        loc="lower right",
        fontsize=8,
    )
    save_figure(fig, output, "figure_05_lattice_parameter")


def plot_coefficients(
    simulation: pd.DataFrame,
    experiment: pd.DataFrame,
    literature: pd.DataFrame,
    model: str,
    output: Path,
    composition_fits: pd.DataFrame,
) -> None:
    columns = ["a_0", "a_1", "alpha" if model == "linear" else "a_2"]
    labels = [
        "a₀ (nm)",
        "a₁ (10⁻⁶ nm/K)",
        "α (10⁻⁶ K⁻¹)" if model == "linear" else "a₂ (10⁻⁹ nm/K²)",
    ]
    fig, axes = plt.subplots(3, 1, figsize=(6, 8), sharex=True)
    for ax, column, label in zip(axes, columns, labels, strict=True):
        ax.scatter(simulation.System, simulation[column], label="MD")
        x = np.linspace(0, 1, 100)
        fit = composition_fits.loc[
            (composition_fits.model == model) & (composition_fits.coefficient == column)
        ].iloc[0]
        ax.plot(x, fit.intercept + fit.slope * x, color="C0")
        ax.scatter(experiment.System, experiment[column], marker="x", label="Experiment")
        selected = literature[(literature.model == model) & (literature.coefficient == column)]
        for source, group in selected.groupby("source"):
            ax.plot(
                group.carbon_fraction, group.value, "--", marker="s", markersize=3, label=source
            )
        ax.set_ylabel(label)
        ax.legend(fontsize=7)
    axes[-1].set_xlabel("Carbon fraction x in TiCₓN₁₋ₓ")
    save_figure(
        fig,
        output,
        "figure_06_linear_coefficients"
        if model == "linear"
        else "figure_07_quadratic_coefficients",
    )
