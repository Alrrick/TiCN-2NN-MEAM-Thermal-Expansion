# How I analyze the LAMMPS logs

To follow a calculation, start with the [sample command](../README.md#follow-the-averaging-method-in-section-222).
It reads the volume at each time step recorded in a plateau, converts it
to a lattice parameter and averages the last 15 ps. The figure command
uses the same reader and averages each full plateau.

| Step | Python files |
| --- | --- |
| Read the command options | [cli.py](cli.py) |
| Select plateaus and average samples | [io.py](io.py) |
| Fit lines and curves and calculate uncertainties | [fitting.py](fitting.py) |
| Combine the simulations with [comparison data](data/README.md) | [paper.py](paper.py) |
| Draw Figs. 1b and 5–7 | [plotting.py](plotting.py) |
| Record settings, versions and file fingerprints | [provenance.py](provenance.py) |

## Calculate the values in Table 1

I use `TiCN-2NN-MEAM-Thermal-Expansion` as the distribution name and
`ticn_analysis` for Python imports. Run this example from the repository
root in Python or [Jupyter](../analysis.ipynb).

```python
from pathlib import Path
from ticn_analysis.paper import generate_paper_figures

tables = generate_paper_figures(
    Path("results/library_example"),
    legacy_rounding=True,
)
print(tables["linear_df"])
```

This call writes the figures and tables and returns the tables as pandas DataFrames. A DataFrame is a labeled table that I can inspect or use in further calculations.

I express sample and summary lattice parameters in Å and fit coefficients in nm-based units. The [output guide](../docs/OUTPUTS.md) defines the exported columns and scales. The [methods guide](../docs/REPRODUCIBILITY.md) explains reference choices and uncertainty calculations.

Look for `System = 0.5` in the printed table. For [case C](../Thermal_exp_3_con_0_barr/C-Ti%28C0.5%2CN0.5%29/README.md),
the `alpha` column gives 8.5111 in units of 10⁻⁶ K⁻¹.

[Tests](../tests/README.md) · [Development setup](../CONTRIBUTING.md) · [Repository guide](../README.md)
