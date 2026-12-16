# Figures 1b and 5–7

The [notebook](../analysis.ipynb) and the command line use the same
`ticn_analysis` functions. After [setting up Python](../README.md#quick-start),
run the figure command from the repository root.

```bash
python generate_paper_figures.py
```

The command saves the plots, CSV tables and `analysis_report.txt` in
`results/paper_figures/`. Use `--output-dir` to select another folder.
For an interactive view, install Jupyter separately and run the notebook
cells in order.

## Connect the figures to the physics

| Figure | Output |
| --- | --- |
| 1b: heating schedule | `figure_01b_heating_schedule.png` and `.pdf` |
| 5: lattice size versus temperature | `figure_05_lattice_parameter.png` and `.pdf` |
| 6: straight-line fit results | `figure_06_linear_coefficients.png` and `.pdf` |
| 7: curved-fit results | `figure_07_quadratic_coefficients.png` and `.pdf` |

Figure 5 compares the simulated lattice parameters with the TiC and TiN
measurements reported in the paper. Other contributors performed the
XRD analysis. Figures 6 and 7 show how the fitted coefficients change
with the fraction of carbon. The [comparison tables](../ticn_analysis/data/README.md)
give the sources and units.

## How the figure calculations work

The analysis averages each full plateau, then fits a line and a quadratic
curve to the means. The fitted line at 300 K supplies the reference for
the average expansion coefficient. The default calculation retains full
precision. To compare with the printed tables, run the following command.

```bash
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

Legacy mode rounds the fitted reference to four decimal places in nm
before division. It also rounds the coefficient tables before fitting
the trend across compositions. The [methods guide](REPRODUCIBILITY.md)
compares these results with the final-15-ps analysis.

## How to interpret the error bars

For each simulated point in Figure 5, the error bars represent the sample
standard deviation divided by the square root of the sample count.
This estimate assumes independent readings. Nearby readings can be
correlated, which can make the bars too small. The bars describe the
precision of a mean within one `v1` run. Variation between independent
runs requires a separate comparison.

For the experimental points, the horizontal bars use the original 1 K
convention and the vertical bars show the supplied lattice parameter spread.

## Compare with the published MD results

The integration test checks all eight image files in both precision modes
and compares the rounded coefficients with the [reference tables](../tests/fixtures/README.md).
The following values match Table 1 at its printed precision in legacy mode.

| Carbon fraction x | Slope (10⁻⁶ nm/K) | Average expansion coefficient (10⁻⁶ K⁻¹) |
| --- | ---: | ---: |
| 1.00 | 3.0116 | 6.9696 |
| 0.75 | 3.4625 | 8.0430 |
| 0.50 | 3.6487 | 8.5111 |
| 0.25 | 3.7399 | 8.7606 |
| 0.00 | 3.7719 | 8.8855 |
