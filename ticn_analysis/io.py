"""Extract cubic lattice parameters from the archived TiCN LAMMPS runs.

The default analysis uses the final 15 ps of each constant-temperature run.
Use --window-ps 0 to reproduce the original full-plateau averaging policy.
Lattice parameters in sample CSVs are angstroms; fit coefficients use nm.
"""

import csv
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LOG_ROOT = ROOT / "Thermal_exp_3_con_0_barr"
COLUMNS = ["system", "step", "temperature", "lattice_parameter", "block"]


def read_thermal_exp_log(file_name: str | Path) -> list[list[list[float]]]:
    """Read complete thermo blocks, rejecting truncated or nonnumeric tables."""
    blocks: list[list[list[float]]] = []
    rows: list[list[float]] | None = None
    with open(file_name, encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            fields = line.split()
            if fields == ["Step", "PotEng", "KinEng", "Temp", "Volume", "Press"]:
                if rows is not None:
                    raise ValueError(f"{file_name}:{line_number}: unfinished thermo block")
                rows = []
            elif rows is not None:
                if line.startswith("Loop time"):
                    if not rows:
                        raise ValueError(f"{file_name}: empty thermo block")
                    blocks.append(rows)
                    rows = None
                elif fields:
                    try:
                        values = [float(value) for value in fields]
                    except ValueError as error:
                        raise ValueError(
                            f"{file_name}:{line_number}: unexpected thermo row"
                        ) from error
                    if len(values) != 6 or not np.isfinite(values).all():
                        raise ValueError(f"{file_name}:{line_number}: invalid thermo row")
                    rows.append(values)
    if rows is not None:
        raise ValueError(f"{file_name}: truncated thermo block")
    if not blocks:
        raise ValueError(f"{file_name}: no supported thermo blocks")
    return blocks


def thermal_step_indices(block_count: int, limit: int = 46) -> range:
    """Skip minimization (0), initial drag (1), and odd-indexed ramps."""
    return range(2, min(block_count, limit + 1), 2)


# Preserve the original public name for existing notebooks.
thermal_step_indeces = thermal_step_indices


def make_csv_from_log(
    file_name: str | Path,
    log_root: str | Path = DEFAULT_LOG_ROOT,
    cells_per_axis: int = 8,
    max_temperature: int = 2500,
) -> pd.DataFrame:
    """Export all plateau samples with correctly quoted composition names.

    Assumes the archived schedule: 300 K initially, then 100 K increments,
    alternating ramps and plateaus. Volume^(1/3)/cells_per_axis is valid
    only for a cubic supercell with equal replication in all directions.
    """
    if (
        not isinstance(cells_per_axis, int)
        or not isinstance(max_temperature, int)
        or cells_per_axis <= 0
        or max_temperature < 300
        or (max_temperature - 300) % 100
    ):
        raise ValueError("Use positive cell count and a maximum of 300 + 100*n K")
    logs = sorted(Path(log_root).glob("*/temp_v1.log"))
    if not logs:
        raise ValueError(f"No */temp_v1.log files in {log_root}")
    records = []
    limit = 2 + 2 * ((max_temperature - 300) // 100)
    for log in logs:
        blocks = read_thermal_exp_log(log)
        if len(blocks) <= limit:
            raise ValueError(f"{log}: missing requested temperature plateaus")
        for index in thermal_step_indices(len(blocks), limit):
            target = 300 + ((index - 2) // 2) * 100
            for step, _potential, _kinetic, temperature, volume, _pressure in blocks[index]:
                if volume <= 0:
                    raise ValueError(f"{log}: nonpositive volume")
                records.append(
                    [log.parent.name, step, temperature, volume ** (1 / 3) / cells_per_axis, target]
                )
    with open(file_name, "w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(COLUMNS)
        writer.writerows(records)
    return pd.DataFrame(records, columns=COLUMNS)


def analyse_csv_file(
    csv_file_name: str | Path, window_ps: float = 15, timestep_ps: float = 0.001
) -> pd.DataFrame:
    """Read sample CSV and apply the shared summarization policy."""
    return summarize_samples(pd.read_csv(csv_file_name), window_ps, timestep_ps)


def summarize_samples(
    data: pd.DataFrame, window_ps: float = 15, timestep_ps: float = 0.001
) -> pd.DataFrame:
    """Summarize plateau samples; standard deviations describe fluctuations.

    The final window includes samples exactly at its lower boundary. These
    correlated time samples do not establish independent-run uncertainties.
    """
    if not np.isfinite([window_ps, timestep_ps]).all() or window_ps < 0 or timestep_ps <= 0:
        raise ValueError("Window must be nonnegative and timestep positive")
    if list(data.columns) != COLUMNS or not isinstance(data.index, pd.RangeIndex):
        raise ValueError("Unsupported CSV layout; regenerate from the logs")
    validate_numeric_table(data, ["step", "temperature", "lattice_parameter", "block"])
    if (data["lattice_parameter"] <= 0).any() or (data["temperature"] <= 0).any():
        raise ValueError("Lattice parameters and temperatures must be positive")
    if data.duplicated(["system", "block", "step"]).any():
        raise ValueError("Duplicate steps within a plateau")
    if window_ps:
        groups = data.groupby(["system", "block"])["step"]
        ends = groups.transform("max")
        starts = groups.transform("min")
        if ((ends - starts) * timestep_ps < window_ps - 1e-9).any():
            raise ValueError("Requested window exceeds an available plateau")
        data = data[(ends - data["step"]) * timestep_ps <= window_ps + 1e-9]
    return data.groupby(["system", "block"], as_index=False).agg(
        sample_count=("step", "size"),
        final_step=("step", "max"),
        temp_mean=("temperature", "mean"),
        temp_std=("temperature", "std"),
        latt_mean=("lattice_parameter", "mean"),
        latt_std=("lattice_parameter", "std"),
    )


def validate_numeric_table(data: pd.DataFrame, columns: list[str]) -> None:
    """Check identifiers and finite numeric values at the analysis boundary."""
    required = {"system", *columns}
    if not required.issubset(data.columns):
        raise ValueError(f"Missing required columns: {sorted(required - set(data.columns))}")
    if (
        data.empty
        or data["system"].isna().any()
        or data["system"].astype(str).str.strip().eq("").any()
    ):
        raise ValueError("A nonempty table with system identifiers is required")
    for column in columns:
        if (
            data[column].isna().any()
            or not pd.api.types.is_numeric_dtype(data[column])
            or pd.api.types.is_complex_dtype(data[column])
            or pd.api.types.is_bool_dtype(data[column])
            or not np.isfinite(data[column]).all()
        ):
            raise ValueError(f"{column} must contain finite numeric values")
