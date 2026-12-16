# Automated repository checks

I use GitHub Actions to run the code checks on pushes and pull requests. The workflow is stored in [workflows/ci.yml](workflows/ci.yml).

I check Python 3.10 and 3.12. For each version, the workflow installs the dependencies and development tools, checks code style and types, runs the tests, and builds the Python package. I then install the wheel and run both commands outside the checkout to check the packaged comparison tables and the archive path. Plotting uses a noninteractive backend so that figures can be saved on a server.

I can run the same checks locally by following [CONTRIBUTING.md](../CONTRIBUTING.md). The [test guide](../tests/README.md) explains the numerical and workflow checks.

[Return to the repository guide](../README.md).
