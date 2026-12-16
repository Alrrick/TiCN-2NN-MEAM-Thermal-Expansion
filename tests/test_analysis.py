"""Regression checks for archive fidelity and scientific analysis conventions."""

import csv
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from thermal_data_analysis import (
    ROOT,
    analyse_csv_file,
    fit_lattice_parameters,
    make_csv_from_log,
    read_thermal_exp_log,
    thermal_step_indices,
)


class AnalysisTests(unittest.TestCase):
    def test_archive_values_and_window(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "samples.csv"
            samples = make_csv_from_log(path)
            with open(ROOT / "tests" / "fixtures" / "archive_samples.csv") as stream:
                legacy = list(csv.reader(stream))[1:]
            self.assertEqual(len(samples), 57730)
            self.assertEqual(samples["system"].tolist(), [r[0] + "," + r[1] for r in legacy])
            np.testing.assert_array_equal(
                samples.iloc[:, 1:].to_numpy(), np.array([r[2:] for r in legacy], dtype=float)
            )
            summary = analyse_csv_file(path)
            self.assertEqual(len(summary), 115)
            self.assertTrue((summary["sample_count"] == 151).all())
            full = analyse_csv_file(path, window_ps=0)
            self.assertEqual(full["sample_count"].sum(), 57730)
            with self.assertRaises(ValueError):
                analyse_csv_file(path, window_ps=60)

    def test_incomplete_log_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "truncated.log"
            path.write_text("Step PotEng KinEng Temp Volume Press\n0 -1 1 300 512 0\n")
            with self.assertRaisesRegex(ValueError, "truncated"):
                read_thermal_exp_log(path)

    def test_block_indices_stay_in_bounds(self):
        self.assertEqual(list(thermal_step_indices(4)), [2])
        self.assertEqual(list(thermal_step_indices(5)), [2, 4])

    def test_known_linear_model_and_units(self):
        temperature = np.arange(300, 1000, 100)
        lattice_nm = 0.4 + 3e-6 * temperature
        summary = pd.DataFrame(
            dict(
                system="example",
                block=temperature,
                temp_mean=temperature,
                latt_mean=lattice_nm * 10,
            )
        )
        fits = fit_lattice_parameters(summary)
        linear = fits.loc[fits["degree"] == 1].iloc[0]
        self.assertAlmostEqual(linear["a0_nm"], 0.4)
        self.assertAlmostEqual(linear["a1_nm_per_K"], 3e-6)
        self.assertAlmostEqual(linear["alpha_average_per_K"], 3e-6 / lattice_nm[0])
        self.assertAlmostEqual(linear["r_squared"], 1)


if __name__ == "__main__":
    unittest.main()
