# How I analyzed the LAMMPS logs

I wrote `ticn_analysis` to calculate lattice parameters and expansion
coefficients from the volumes recorded by LAMMPS. You can use the same
functions from the command line, in [Jupyter](../analysis.ipynb) or in
your own Python scripts.

For the [sample analysis](../README.md#follow-the-averaging-method-in-section-222),
I converted each volume to a lattice parameter and averaged the last
15 ps of each plateau. For the paper figures, I used the same readings
and averaged each plateau in full.

| Step | Python files |
| --- | --- |
| Read the command options | [cli.py](cli.py) |
| Select plateaus and average samples | [io.py](io.py) |
| Fit lines and curves and calculate uncertainties | [fitting.py](fitting.py) |
| Combine the simulations with [comparison data](data/README.md) | [paper.py](paper.py) |
| Draw Figs. 1b and 5–7 | [plotting.py](plotting.py) |
| Record settings, versions and file fingerprints | [provenance.py](provenance.py) |

## Calculate the values in Table 1

If you want to compare the five compositions directly, run this example
from the repository root. The distribution is called
`TiCN-2NN-MEAM-Thermal-Expansion` and the Python import is `ticn_analysis`.

```python
from pathlib import Path
from ticn_analysis.paper import generate_paper_figures

tables = generate_paper_figures(
    Path("results/library_example"),
    legacy_rounding=True,
)
print(tables["linear_df"])
```

The function saves the plots and tables in `results/library_example/`.
It also returns the tables as pandas DataFrames, so you can work with
the values directly in Python.

In the printed table, look for `System = 0.5`. This is
[case C](../Thermal_exp_3_con_0_barr/C-Ti%28C0.5%2CN0.5%29/README.md).
The `alpha` column gives **8.5111 × 10⁻⁶ K⁻¹** after applying the scale
used in Table 1.

I kept the sample and summary lengths in Å and converted them to nm
before fitting. See the [output guide](../docs/OUTPUTS.md) for column
units and the [methods guide](../docs/REPRODUCIBILITY.md) for reference
lengths and uncertainties.

[Tests](../tests/README.md) · [Development setup](../CONTRIBUTING.md) · [Repository guide](../README.md)
