# Checks for the scientific analysis

I use these tests to check that the code reads the archived measurements correctly, follows the stated equations, and generates the expected output files.

[Return to the repository guide](../README.md).

## Run the tests

After installing the project dependencies, I run this command from the repository root:

```bash
python -m unittest discover -s tests -v
```

A successful run ends with `OK`. The workflow tests generate temporary figures and tables, so they take longer than the individual numerical checks.

## Understand the coverage

| File | What I check |
| --- | --- |
| [test_analysis.py](test_analysis.py) | Archived sample values, plateau windows, block selection, and a known linear model |
| [test_numerics.py](test_numerics.py) | Linear and quadratic fits, units, covariance, reference choices, and input validation |
| [test_workflows.py](test_workflows.py) | Command-line execution, both figure precision modes, numerical reference tables, and run records |
| [fixtures/](fixtures/README.md) | Saved coefficient tables used to check the original rounding convention |

I use analytical examples to check the mathematics and archived values to check compatibility with the publication workflow. These checks establish numerical behavior under the tested conditions. I assess the physical model through its assumptions and comparisons with the research data.

For the broader development checks, I follow [CONTRIBUTING.md](../CONTRIBUTING.md). The same check sequence runs through [GitHub Actions](../.github/AUTOMATION.md).
