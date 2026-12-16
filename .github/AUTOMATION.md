# Automated repository checks

GitHub Actions runs the code checks on pushes and pull requests. The workflow is stored in [workflows/ci.yml](workflows/ci.yml).

The workflow tests Python 3.10 and 3.12. For each version, the workflow installs the dependencies and development tools, checks code style and types, runs the tests, and builds the Python package. It then installs the wheel and runs both commands outside the checkout to check the packaged comparison tables and the archive path. Plotting uses a noninteractive backend so that figures can be saved on a server.

For local checks, follow [CONTRIBUTING.md](../CONTRIBUTING.md). The [test guide](../tests/README.md) explains the numerical and workflow checks.

[Return to the repository guide](../README.md).
