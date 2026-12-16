# How I check the Python analysis on GitHub

I use [GitHub Actions](ci.yml) to test the analysis on Python 3.10 and
3.12 after each push and pull request. The workflow also builds the
package and runs both installed commands outside the repository.

You can follow the [development guide](../../CONTRIBUTING.md) to run
the checks locally. To see which results the tests compare with the
original analysis, open the [test guide](../../tests/README.md).

[Automation guide](../AUTOMATION.md) · [Repository guide](../../README.md)
