# Legacy numerical regression fixtures

`legacy_linear.csv` and `legacy_quadratic.csv` are the simulation coefficient
CSV outputs captured from the original notebook runner before this refactor.
They cover five compositions and preserve the historical four-decimal rounding.
The integration test compares the new `--legacy-rounding` output against these
frozen values. This checks migration fidelity, not independent scientific truth.
Analytical synthetic cases separately test the numerical implementation.
