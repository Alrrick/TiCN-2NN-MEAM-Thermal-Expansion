# Reference data for the regression tests

The [original sample export](archive_samples.csv) contains 57,730 rows.
The archive test compares every numerical sample with this table.
The fixture retains the original format. New CSV exports quote composition
names because they contain commas.

The original notebook produced [linear](legacy_linear.csv) and
[quadratic](legacy_quadratic.csv) coefficients for all five compositions.
The workflow tests compare the output of `--legacy-rounding` against these
four-decimal values. Separate tests use known equations to check the fits.

[Test instructions](../README.md) · [Column names and units](../../docs/OUTPUTS.md)
