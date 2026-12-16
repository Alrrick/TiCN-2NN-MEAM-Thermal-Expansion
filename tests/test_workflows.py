"""End-to-end artifact, legacy compatibility, and provenance checks."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from ticn_analysis.io import ROOT, read_thermal_exp_log
from ticn_analysis.provenance import sha256


class WorkflowTests(unittest.TestCase):
    def test_figure_cli_and_legacy_tables(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            environment = dict(os.environ, MPLCONFIGDIR=str(output / "mpl"), MPLBACKEND="Agg")
            for legacy in (False, True):
                destination = output / ("legacy" if legacy else "precise")
                command = [
                    sys.executable,
                    str(ROOT / "generate_paper_figures.py"),
                    "--output-dir",
                    str(destination),
                ]
                if legacy:
                    command.append("--legacy-rounding")
                result = subprocess.run(
                    command,
                    cwd=directory,
                    env=environment,
                    capture_output=True,
                    text=True,
                    timeout=120,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                for stem in [
                    "figure_01b_heating_schedule",
                    "figure_05_lattice_parameter",
                    "figure_06_linear_coefficients",
                    "figure_07_quadratic_coefficients",
                ]:
                    for extension, signature in [("png", b"\x89PNG"), ("pdf", b"%PDF")]:
                        artifact = destination / f"{stem}.{extension}"
                        self.assertGreater(artifact.stat().st_size, 1000)
                        self.assertTrue(artifact.read_bytes().startswith(signature))
                manifest = json.loads((destination / "manifest.json").read_text())
                self.assertEqual(manifest["settings"]["legacy_rounding"], legacy)
                self.assertEqual(manifest["settings"]["reference"], "fitted")
                self.assertEqual(manifest["settings"]["window_ps"], 0)
                self.assertEqual(len(manifest["inputs"]), 7)
                for path, digest in manifest["inputs"].items():
                    self.assertEqual(sha256(Path(path)), digest)
                self.assertIn("fitting.py", manifest["source_sha256"])
                for model in ("linear", "quadratic"):
                    actual = pd.read_csv(destination / f"{model}_df.csv").sort_values("System")
                    if legacy:
                        expected = pd.read_csv(
                            ROOT / "tests" / "fixtures" / f"legacy_{model}.csv"
                        ).sort_values("System")
                        np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-8)
                if not legacy:
                    linear = pd.read_csv(destination / "linear_df.csv")
                    self.assertTrue((linear.a_0 != linear.a_0.round(4)).any())

    def test_sample_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(ROOT / "thermal_data_analysis.py"), "--output-dir", directory],
                capture_output=True,
                text=True,
                timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = Path(directory)
            self.assertEqual(len(pd.read_csv(output / "fits.csv")), 10)
            manifest = json.loads((output / "manifest.json").read_text())
            self.assertEqual(manifest["settings"]["reference"], "measured")
            self.assertEqual(manifest["settings"]["window_ps"], 15)
            self.assertEqual(len(manifest["inputs"]), 5)
            for path, digest in manifest["inputs"].items():
                self.assertEqual(sha256(Path(path)), digest)

    def test_parser_rejects_invalid_blocks(self):
        header = "Step PotEng KinEng Temp Volume Press\n"
        for content in [
            "",
            header + "Loop time\n",
            header + "bad row\n",
            header + "0 1 2 nan 4 5\n",
            header + "0 1 2 3 4\n",
            header + header,
        ]:
            with self.subTest(content=content), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "log"
                path.write_text(content)
                with self.assertRaises(ValueError):
                    read_thermal_exp_log(path)
