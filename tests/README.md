# How I check the analysis

I used examples with solutions you can calculate by hand to check the
fitting equations. To check the LAMMPS reader, I compared all 57,730
samples with the [original export](fixtures/README.md).

You can run the same checks directly from the saved logs. After
[setting up Python](../README.md#quick-start), run this command from
the repository root.

```bash
python -m unittest discover -s tests -v
```

A successful run ends with `OK`. The workflow tests generate temporary figures and tables, so they take longer than the individual numerical checks.

## What each test checks

| File | Calculation or result |
| --- | --- |
| [test_analysis.py](test_analysis.py) | Archived sample values, plateau windows, block selection, and a known linear model |
| [test_numerics.py](test_numerics.py) | Linear and quadratic fits, units, covariance, reference choices, and input validation |
| [test_workflows.py](test_workflows.py) | Command-line execution, both figure precision modes, numerical reference tables, and run records |
| [fixtures/](fixtures/README.md) | Archived samples and coefficient tables used to check the original rounding convention |

For the full set of code and package checks, see the [development guide](../CONTRIBUTING.md)
and the [GitHub workflow](../.github/workflows/README.md).

[Repository guide](../README.md)
