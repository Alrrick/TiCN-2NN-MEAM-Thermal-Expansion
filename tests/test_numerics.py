"""Independent numerical checks and validation of analysis boundaries."""

import unittest

import numpy as np
import pandas as pd

from ticn_analysis.fitting import PolynomialFit, fit_lattice_parameters, fit_polynomial
from ticn_analysis.io import COLUMNS, summarize_samples


class NumericalTests(unittest.TestCase):
    def setUp(self):
        self.temperature = np.arange(300.0, 1000.0, 100.0)
        self.summary = pd.DataFrame(
            dict(
                system="test",
                block=self.temperature,
                temp_mean=self.temperature,
                latt_mean=10 * (0.4 + 3e-6 * self.temperature),
            )
        )

    def test_quadratic_solution_and_units(self):
        expected = np.array([0.4, 3e-6, 2e-10])
        y = np.polynomial.polynomial.polyval(self.temperature, expected)
        fit = fit_polynomial(self.temperature, y, 2)
        np.testing.assert_allclose(fit.coefficients, expected, rtol=1e-9)
        np.testing.assert_allclose(fit.predict(self.temperature), y, atol=1e-14)
        self.assertAlmostEqual(fit.r_squared, 1.0)

    def test_covariance_matches_independent_linear_formula(self):
        x = self.temperature
        y = 0.4 + 3e-6 * x + np.array([1, -2, 1, 0, 2, -1, -1]) * 1e-5
        fit = fit_polynomial(x, y, 1)
        design = np.column_stack([np.ones(len(x)), x])
        residuals = y - design @ fit.coefficients
        expected = np.linalg.inv(design.T @ design) * (residuals @ residuals / (len(x) - 2))
        np.testing.assert_allclose(fit.covariance, expected, rtol=1e-9)

    def test_covariance_propagation_uses_cross_terms(self):
        covariance = np.array([[4e-8, -1e-11], [-1e-11, 9e-14]])
        fit = PolynomialFit(np.array([0.4, 3e-6]), covariance, 0.99)
        gradient = np.array([1.0, 300.0])
        self.assertAlmostEqual(fit.prediction_error(300), np.sqrt(gradient @ covariance @ gradient))
        c = fit.coefficients
        numerical = []
        for i, epsilon in enumerate([1e-6, 1e-10]):
            delta = np.zeros(2)
            delta[i] = epsilon

            def alpha(coefficients):
                return coefficients[1] / (coefficients[0] + 300 * coefficients[1])

            numerical.append((alpha(c + delta) - alpha(c - delta)) / (2 * epsilon))
        gradient = np.array(numerical)
        self.assertAlmostEqual(
            fit.alpha_error() / np.sqrt(gradient @ covariance @ gradient), 1.0, places=7
        )

    def test_reference_policies_and_precision(self):
        self.summary.loc[0, "latt_mean"] += 0.001
        measured = fit_lattice_parameters(self.summary).iloc[0]
        fitted = fit_lattice_parameters(self.summary, reference="fitted").iloc[0]
        legacy = fit_lattice_parameters(
            self.summary, reference="fitted", legacy_rounding=True
        ).iloc[0]
        self.assertAlmostEqual(measured.a300_nm, self.summary.latt_mean.iloc[0] / 10)
        self.assertAlmostEqual(fitted.a300_nm, fitted.a0_nm + 300 * fitted.a1_nm_per_K)
        self.assertEqual(legacy.a300_nm, round(fitted.a300_nm, 4))
        self.assertNotEqual(fitted.alpha_average_per_K, legacy.alpha_average_per_K)

    def test_missing_and_duplicate_reference(self):
        for table in [self.summary.iloc[1:], pd.concat([self.summary, self.summary.iloc[:1]])]:
            with (
                self.subTest(rows=len(table)),
                self.assertRaisesRegex(ValueError, "exactly one 300 K"),
            ):
                fit_lattice_parameters(table)

    def test_invalid_fitting_data(self):
        for bad in [np.nan, np.inf, -1.0]:
            table = self.summary.copy()
            table.loc[2, "latt_mean"] = bad
            with self.subTest(value=bad), self.assertRaises(ValueError):
                fit_lattice_parameters(table)
        with self.assertRaisesRegex(ValueError, "distinct"):
            fit_polynomial(np.full(7, 300.0), np.full(7, 0.4), 2)
        with self.assertRaisesRegex(ValueError, "four plateaus"):
            fit_lattice_parameters(self.summary.iloc[:3])
        with self.assertRaisesRegex(ValueError, "Missing required"):
            fit_lattice_parameters(self.summary.drop(columns="temp_mean"))
        with self.assertRaisesRegex(ValueError, "nonempty"):
            fit_lattice_parameters(self.summary.iloc[:0])

    def test_window_boundary_and_invalid_samples(self):
        samples = pd.DataFrame(
            [["test", step, 300.0, 4.0, 300] for step in [0, 100, 200]], columns=COLUMNS
        )
        summary = summarize_samples(samples, window_ps=0.1)
        self.assertEqual(summary.sample_count.iloc[0], 2)
        for window, timestep in [(np.nan, 0.001), (0, np.inf), (-1, 0.001), (0, 0)]:
            with self.subTest(window=window), self.assertRaises(ValueError):
                summarize_samples(samples, window, timestep)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            summarize_samples(pd.concat([samples, samples], ignore_index=True), 0)
        samples.loc[1, "temperature"] = np.nan
        with self.assertRaisesRegex(ValueError, "finite"):
            summarize_samples(samples, 0)
