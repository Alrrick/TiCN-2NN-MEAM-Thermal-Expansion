# How I plot the LAMMPS results

I turn the LAMMPS measurements into four plots: the heating schedule, lattice expansion, and the linear and quadratic fit coefficients. I use the same `ticn_analysis/` library from the notebook and the command line.

## Run the figure code

First, follow the setup steps in my [main guide](../README.md#quick-start). Then run this command from the main folder:

```bash
python generate_paper_figures.py
```

I save the results in `results/paper_figures/`. To choose a different folder, use:

```bash
python generate_paper_figures.py --output-dir results/my_figures
```

Each plot has a PNG copy for quick viewing and a PDF copy that stays sharp when enlarged. I also save the data tables and an `analysis_report.txt` file with the printed calculations.

If you prefer to work inside the notebook, install Jupyter separately, open the notebook from the repository's main folder, and run all cells in order.

## Connect the figures to the physics

| Figure | Output |
| --- | --- |
| 1b: heating schedule | I generate `figure_01b_heating_schedule.png` and `.pdf` |
| 5: lattice size versus temperature | I generate `figure_05_lattice_parameter.png` and `.pdf` |
| 6: straight-line fit results | I generate `figure_06_linear_coefficients.png` and `.pdf` |
| 7: curved-fit results | I generate `figure_07_quadratic_coefficients.png` and `.pdf` |

I read Figure 5 as the change in lattice size with temperature. In Figures 6 and 7, I compare how the fitted coefficients change with carbon fraction. I compare my calculations with experimental values reported in the paper. Other contributors performed the XRD analysis.

## How I calculate these plots

I average all measurements in each constant-temperature plateau. I then fit a line and a quadratic curve to those averages. A quadratic curve adds a term proportional to temperature squared, so it can bend.

For the average expansion coefficient, I use the line's fitted lattice parameter
at 300 K as a reference. By default, all calculations retain full precision.
For the original rounding convention and printed paper tables, run:

```bash
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

Legacy mode rounds the reference to four decimal places in nm before division
and rounds coefficient tables before composition fitting. This is an explicit
reproduction option; it can change the final digits compared with the default.

The packaged `ticn_analysis/data/experimental.csv` contains 24 experimental lattice measurements: 12 for TiC and 12 for TiN. Comparison values from earlier studies are in `literature.csv`; the adjacent README documents provenance and units. Values were transferred unchanged from the original notebook.

I use whole-plateau averages for the publication-table workflow. I also provide a final-15-ps analysis to study the settled part of each plateau. My [methods guide](REPRODUCIBILITY.md) records the averaging and reference choices for both commands.

## How I interpret the error bars

For the simulation points, I use the original calculation `std / sqrt(n)`: the spread of the samples divided by the square root of their count. This formula assumes independent samples. Nearby measurements in a simulation can be related, so these error bars do not fully account for that relationship.

I analyze the saved `v1` trajectory for each composition. I interpret the plotted bars as within-run statistical estimates and keep them distinct from variation between independent simulations.

## Compare with the published MD results

I use the integration test to run the figure command in both precision modes and check all eight PNG/PDF artifacts. I compare the rounded results with [reference tables](../tests/fixtures/README.md) from the original analysis. In legacy mode, the five MD linear slopes and average expansion coefficients match Table 1 at its printed precision:

| Carbon fraction x | Slope (10⁻⁶ nm/K) | Average expansion coefficient (10⁻⁶ K⁻¹) |
| --- | ---: | ---: |
| 1.00 | 3.0116 | 6.9696 |
| 0.75 | 3.4625 | 8.0430 |
| 0.50 | 3.6487 | 8.5111 |
| 0.25 | 3.7399 | 8.7606 |
| 0.00 | 3.7719 | 8.8855 |

I retain full precision for routine calculations and use `--legacy-rounding` for the original printed-table convention. The experimental and literature comparison series follow the values recorded in the original analysis notebook, with their units and sources documented in `ticn_analysis/data/README.md`.
