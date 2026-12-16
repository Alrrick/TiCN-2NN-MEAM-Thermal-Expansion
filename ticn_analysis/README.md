# Python analysis library

I keep the scientific calculations in this package so that the scripts and notebook use the same methods. I read the LAMMPS logs, summarize the selected samples, fit the lattice parameters, and render the figures through these modules.

[Return to the repository guide](../README.md).

## Follow the calculation

| Module | Responsibility |
| --- | --- |
| [io.py](io.py) | Read complete thermo tables, calculate lattice samples, check values, and average plateau windows |
| [fitting.py](fitting.py) | Fit linear and quadratic models, calculate reference values, and propagate fit uncertainty |
| [paper.py](paper.py) | Combine the MD and comparison tables and coordinate the paper-figure workflow |
| [plotting.py](plotting.py) | Draw and save the heating, lattice, and coefficient plots |
| [provenance.py](provenance.py) | Record analysis settings, file fingerprints, software versions, and Git metadata |
| [cli.py](cli.py) | Read command-line options and launch each workflow |
| [data/](data/README.md) | Store the experimental and literature values used for comparison |

I follow this data path: **LAMMPS log → lattice samples → plateau means → fitted coefficients → figures and tables**.

## Use the library

For routine analysis, I run the top-level scripts from the repository root:

```bash
python thermal_data_analysis.py
python generate_paper_figures.py
```

For a Python session or notebook opened in the repository root, I can generate the publication tables directly:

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

## Develop the analysis

I add new calculations to the relevant module and check them against known numerical examples in [tests/](../tests/README.md). I keep fitting precision until the display step and record changes to units, averaging windows, or reference choices. Installation, formatting, type checks, and packaging are covered in [CONTRIBUTING.md](../CONTRIBUTING.md).
