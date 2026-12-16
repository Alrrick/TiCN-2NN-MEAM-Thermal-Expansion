# Reference tables for the original rounding convention

I store the simulation coefficient tables from the original notebook runner in [legacy_linear.csv](legacy_linear.csv) and [legacy_quadratic.csv](legacy_quadratic.csv). They cover the five compositions and preserve the original four-decimal rounding.

I compare the current `--legacy-rounding` output with these fixed reference values in the workflow tests. This checks that the publication-table convention is preserved. I use separate analytical examples to check the fitting mathematics.

To run the checks, I follow the [test guide](../README.md). For the meaning and units of the coefficients, I use the [output guide](../../docs/OUTPUTS.md).

## Archived sample reference

I keep `archive_samples.csv` as the original 57,730-row sample export. The archive-fidelity test compares every generated numerical sample against this table. I preserve its original format for the test; the analysis commands write current CSVs with quoted composition names.
