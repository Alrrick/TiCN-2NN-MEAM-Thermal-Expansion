# Contributing to TiCN-2NN-MEAM-Thermal-Expansion

I use the [quick-start environment](README.md#quick-start) and run these commands from the repository root.

```bash
python -m pip install -r requirements.txt -e '.[dev]'
ruff check .
ruff format --check .
mypy
python -m unittest discover -s tests -v
python -m build
```

CI runs these checks on Python 3.10 and 3.12. `requirements.txt` records the
validated scientific environment; `pyproject.toml` declares the runtime package
requirements and development tools. The analysis uses NumPy, pandas, and Matplotlib.

I import the library as `ticn_analysis`. An editable install exposes `ticn-analyze` and `ticn-figures`. The original
script commands and imports from `thermal_data_analysis` remain supported,
including the historical `thermal_step_indeces` spelling. An installed wheel
contains the experimental/literature data but not the large simulation archive;
pass `--log-root /path/to/Thermal_exp_3_con_0_barr --output-dir /path/to/output`
when using a wheel. A checkout or editable install defaults to its adjacent archive. I include the logs, inputs, guides and regression fixtures in the source distribution.

## Code organization

- `io.py`: strict archive parsing, sample validation, and averaging.
- `fitting.py`: centered/scaled least squares, reference policies, covariance.
- `plotting.py`: figure rendering from explicit tables; closes saved figures.
- `paper.py`: coordinates paper tables and figures.
- `provenance.py`: input/source hashing and environment records.
- `cli.py`: argument parsing and command-line entry points.

The notebook is a client of the library. Add scientific calculations to the
library first, with tests against an independent analytical result. Keep units
in names and docstrings, retain full precision until display, and document any
intentional changes to publication reproduction. Do not interpret MD
`std/sqrt(n)` bars as independent-run uncertainties.

Public table contracts are checked at runtime: sample columns must match the
archive schema; numeric analysis columns must be finite; physical temperatures
and lattice parameters must be positive. Fits need enough distinct temperatures
and residual degrees of freedom. Measured-reference fits require exactly one
300 K plateau per system. Invalid inputs raise descriptive `ValueError`s.

The test suite includes archived-sample fidelity, known linear/quadratic models,
independent covariance formulas, numerical uncertainty gradients, input failures,
window boundaries, both figure precision modes, and CLI provenance/artifacts.
Legacy fixture provenance is documented in `tests/fixtures/README.md`.
