# How I make the paper figures

Both `Paper2_Analysis.ipynb` and `generate_paper_figures.py` call the same library in `ticn_analysis/`. The command-line tool does not execute notebook cells or depend on notebook variable names.

## Run the figure code

First, follow the setup steps in my [main guide](../README.md#start-here-make-the-figures). Then run this command from the main folder:

```bash
python generate_paper_figures.py
```

I save the results in `results/paper_figures/`. To choose a different folder, use:

```bash
python generate_paper_figures.py --output-dir results/my_figures
```

Each plot has a PNG copy for quick viewing and a PDF copy that stays sharp when enlarged. I also save the data tables and an `analysis_report.txt` file with the printed calculations.

If you prefer to work inside the notebook, install Jupyter separately, open the notebook from the repository's main folder, and run all cells in order.

## Which figures can I make?

| Figure | What I need or generate |
| --- | --- |
| 1a: picture of the atomic structure | I still need the original atom positions and drawing settings |
| 1b: heating schedule | I generate `figure_01b_heating_schedule.png` and `.pdf` |
| 2: TiC X-ray measurements | I still need the measured angles and intensities |
| 3: TiN X-ray measurements | I still need the measured angles and intensities |
| 4: Nelson–Riley plots | I still need the measurements for each X-ray peak and the original analysis code |
| 5: lattice size versus temperature | I generate `figure_05_lattice_parameter.png` and `.pdf` |
| 6: straight-line fit results | I generate `figure_06_linear_coefficients.png` and `.pdf` |
| 7: curved-fit results | I generate `figure_07_quadratic_coefficients.png` and `.pdf` |

I use the Nelson–Riley method to estimate a crystal's lattice parameter from several X-ray peaks. The packaged experimental CSV includes the final lattice values, but those values alone cannot recreate the individual peaks or Figures 2–4.

My generated plots may look slightly different from the final paper layout.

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

**This notebook uses the whole plateau, although my paper describes using the final 15 ps.** I keep this difference visible. The separate sample-analysis command defaults to the final 15 ps; see my [reproduction guide](REPRODUCIBILITY.md).

## How I interpret the error bars

For the simulation points, I use the original calculation `std / sqrt(n)`: the spread of the samples divided by the square root of their count. This formula assumes independent samples. Nearby measurements in a simulation can be related, so these error bars do not fully account for that relationship.

I still need the extra simulation runs and the earlier experimental calculations to check all the paper's uncertainty estimates. I have one saved run for each composition here.

## What I checked and repaired

The integration test runs the figure CLI in both precision modes and checks all eight PNG/PDF artifacts. Frozen pre-refactor tables verify legacy-mode compatibility. In legacy mode, the five MD linear slopes and average expansion coefficients match Table 1 at its printed precision:

| Carbon fraction x | Slope (10⁻⁶ nm/K) | Average expansion coefficient (10⁻⁶ K⁻¹) |
| --- | ---: | ---: |
| 1.00 | 3.0116 | 6.9696 |
| 0.75 | 3.4625 | 8.0430 |
| 0.50 | 3.6487 | 8.5111 |
| 0.25 | 3.7399 | 8.7606 |
| 0.00 | 3.7719 | 8.8855 |

During preparation, I fixed an indentation error, the CSV reading, an extra heating stage, and a table that printed the wrong fit score. I also corrected the fit-error calculations to include how the fitted parameters vary together. The library retains the historical rounding choices only when legacy mode is selected.

The notebook now displays library outputs. Unused trial calculations and duplicated plotting code were removed. The figure layout has been simplified while preserving the plotted quantities and literature series. I have not independently rechecked every literature value against its source.
