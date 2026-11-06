"""Backward-compatible imports and CLI for the TiCN sample analysis."""

from ticn_analysis.cli import analysis_main as main
from ticn_analysis.fitting import fit_lattice_parameters
from ticn_analysis.io import (
    COLUMNS,
    DEFAULT_LOG_ROOT,
    ROOT,
    analyse_csv_file,
    make_csv_from_log,
    read_thermal_exp_log,
    thermal_step_indeces,
    thermal_step_indices,
)

__all__ = [
    "COLUMNS",
    "DEFAULT_LOG_ROOT",
    "ROOT",
    "analyse_csv_file",
    "fit_lattice_parameters",
    "make_csv_from_log",
    "read_thermal_exp_log",
    "thermal_step_indeces",
    "thermal_step_indices",
    "main",
]

if __name__ == "__main__":
    main()
