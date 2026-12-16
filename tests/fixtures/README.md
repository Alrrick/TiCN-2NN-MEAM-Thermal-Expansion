# Reference tables for the analysis tests

I kept the [original sample export](archive_samples.csv) so you can check
the LAMMPS reader against all 57,730 saved readings. The composition
names contain commas. I preserved the original file here and used
quotation marks around those names in the new CSV exports.

To check the rounding used for the paper, compare the results of
`--legacy-rounding` with the [linear](legacy_linear.csv) and
[quadratic](legacy_quadratic.csv) coefficients from the original notebook.
Both tables cover all five compositions and retain the original rounding
to four decimal places.

You can run these comparisons together with the tests of the fitting equations.

[Test instructions](../README.md) · [Column names and units](../../docs/OUTPUTS.md)
