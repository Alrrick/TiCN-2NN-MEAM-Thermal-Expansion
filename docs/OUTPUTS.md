# How I read the analysis outputs

I save calculated results separately from the archived LAMMPS logs. The default sample analysis writes to `results/`, and the figure workflow writes to `results/paper_figures/`. I can choose another folder with `--output-dir`.

[Return to the documentation guide](README.md) or the [repository guide](../README.md).

## Sample-analysis tables

I generate these files with `python thermal_data_analysis.py`:

| File | What I store |
| --- | --- |
| `samples.csv` | All selected constant-temperature samples, before the averaging window is applied |
| `plateau_summary.csv` | One row for each composition and target temperature, using the selected window |
| `fits.csv` | Linear and quadratic fit results for each composition |
| `manifest.json` | Settings and fingerprints linking the run to its inputs and implementation |

In `samples.csv`, `system` is the composition label, `step` is the simulation step, `temperature` is the measured temperature in K, `lattice_parameter` is in Å, and `block` is the target plateau temperature in K.

In the summary table, `temp_mean` and `latt_mean` are the average temperature and lattice parameter. Their `_std` columns give the sample spread. `sample_count` records the number of values used, and `final_step` identifies the end of the plateau. I keep temperature in K and lattice parameter in Å.

In `fits.csv`, I use nm for `a0_nm`, nm/K for `a1_nm_per_K`, and nm/K² for `a2_nm_per_K2`. `degree` identifies a linear fit (1) or quadratic fit (2). `a300_nm` records the selected reference and `alpha_average_per_K` gives the linear average expansion coefficient in K⁻¹. I use the quadratic model's derivative to evaluate its temperature-dependent expansion.

## Paper-figure outputs

I generate these with `python generate_paper_figures.py`. Each figure has a PNG and a PDF copy; the [figure guide](FIGURES.md) maps filenames to the paper.

| Table or record | What I use it for |
| --- | --- |
| `samples.csv` | Inspect the MD samples used by the workflow |
| `summary_data.csv` | Inspect the combined MD plateau means and experimental comparison points |
| `df_exp_data.csv` | Read the experimental comparison values and their plotting errors |
| `fits.csv` | Inspect the fitted models in nm-based units |
| `linear_df.csv`, `linear_exp_df.csv` | Compare linear MD and experimental fit coefficients |
| `quadratic_df.csv`, `quadratic_exp_df.csv` | Compare quadratic MD and experimental fit coefficients |
| `composition_fits.csv` | Read how each MD coefficient is fitted as a function of carbon fraction |
| `fit_uncertainties.csv` | Read the fit-based uncertainty at 300 K and in the linear expansion coefficient |
| `analysis_report.txt` | Read the analysis choices and tables in text form |
| `manifest.json` | Identify the input files, source code, environment, and settings |

In the figure coefficient tables, `System` is the carbon fraction `x`. I report `a_0` in nm, `a_1` in 10⁻⁶ nm/K, `a_2` in 10⁻⁹ nm/K², and `alpha` in 10⁻⁶ K⁻¹. These scaled units match the paper's tables. In `composition_fits.csv`, `intercept` and `slope` use the corresponding coefficient's scale.

I distinguish sample spread, within-run error bars, and fit uncertainty. My [methods guide](REPRODUCIBILITY.md) gives the definitions and assumptions for each.

## Keep calculation choices with the results

For each comparison, I use a distinct output folder and keep its `manifest.json`. For example:

```bash
python thermal_data_analysis.py --output-dir results/final_15_ps
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

The manifest records file fingerprints called SHA-256 hashes. Matching fingerprints identify the same file contents. I also record the averaging window, reference choice, package versions, and Git revision when available. These records make it possible to trace a result back to the calculation that produced it.
