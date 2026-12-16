# TiCN-2NN-MEAM-Thermal-Expansion

When a coating expands more than the material beneath it, repeated heating and cooling can cause the coating to crack or peel away. I studied how changing the balance of carbon and nitrogen in titanium carbonitride (TiCₓN₁₋ₓ) changes its expansion. This helps me compare coating compositions for high-temperature applications such as cutting tools.

I used LAMMPS to simulate five compositions from TiC to TiN over **300–2500 K**. I calculated the forces between atoms with the second-nearest-neighbor modified embedded-atom method (2NN MEAM). From the volume of each simulated crystal, I calculated its **lattice parameter**, the edge length of one repeating crystal cell.

This repository contains my molecular dynamics (MD) inputs, logs, and Python analysis for [*Thermal expansion of the titanium carbonitride system by molecular dynamics simulations and X-ray diffraction*](https://doi.org/10.1016/j.rineng.2025.107935). Other contributors performed the high-temperature X-ray diffraction (HT-XRD) analysis. I use their reported TiC and TiN lattice measurements from 323.15 to 873.15 K for comparison.

## What I found

**Nitrogen-rich crystals expanded more per degree.** The average linear expansion coefficient rose from 6.97 × 10⁻⁶ K⁻¹ for TiC to 8.89 × 10⁻⁶ K⁻¹ for TiN. These values describe the fractional change in length per kelvin. For example, a freely expanding 1 m length of TiN would grow by about 0.89 mm over a 100 K rise at that average rate.

I fitted both a straight line and a curve to the lattice parameter as a function of temperature. The two fits answer different questions.

| Question | What the paper reports |
| --- | --- |
| How much does the crystal expand on average? | My MD estimates of the average linear expansion coefficient differed from literature values by **2.83% on average** (Table 1). |
| How does the expansion rate change with temperature? | The coefficient of the temperature-squared term differed from literature values by **59% on average** (Table 2). This term had little effect on the overall lattice parameter over the study range. |

I therefore use the [linear equations from the paper](docs/README.md#estimate-expansion-from-composition) to estimate lattice size and average expansion for a chosen carbon fraction. The simulations give a less reliable estimate of the curvature. Figures 5–7 show how these conclusions follow from the fits.

## Find what you need

Follow the links from the saved runs to the fitted coefficients and figures.

| If you want to… | Start here |
| --- | --- |
| Run the analysis and make figures | [Quick start below](#quick-start) |
| Inspect the LAMMPS inputs and saved runs | [Simulation archive](Thermal_exp_3_con_0_barr/README.md) |
| Understand the physics, equations, and settings | [Documentation guide](docs/README.md) |
| Read or reuse the Python implementation | [Analysis library](ticn_analysis/README.md) |
| Identify the comparison data and units | [Data guide](ticn_analysis/data/README.md) |
| Check the numerical calculations | [Test guide](tests/README.md) |
| Understand the automated repository checks | [Automation guide](.github/AUTOMATION.md) |
| Read the generated CSV tables and figures | [Output guide](docs/OUTPUTS.md) |
| Adapt the method to another material | [Adaptation guide](docs/OTHER_MATERIALS.md) |

## Quick start

I use Python 3.10 or 3.12 with the pinned dependencies. The commands below read the archived logs directly. You only need LAMMPS to run new simulations.

Open a terminal in `TiCN-2NN-MEAM-Thermal-Expansion/`, beside `requirements.txt`. On Linux or macOS, I set up an isolated Python environment and generate the figures as follows.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python generate_paper_figures.py
```

I save four plots in `results/paper_figures/`, each as a PNG image and a PDF. Open that folder in your file manager to view them. I also save numerical tables, a calculation report, and a record of the settings used.

| Paper figure | What I plot | Output filename, before `.png` or `.pdf` |
| --- | --- | --- |
| 1b | The simulation heating schedule | `figure_01b_heating_schedule` |
| 5 | Lattice parameter versus temperature | `figure_05_lattice_parameter` |
| 6 | Linear fit coefficients and average expansion versus composition | `figure_06_linear_coefficients` |
| 7 | Quadratic fit coefficients versus composition | `figure_07_quadratic_coefficients` |

To follow the original rounding convention used for the printed paper tables, I run:

```bash
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

I explain the plots and their comparison values in the [figure guide](docs/FIGURES.md).

## Choose an analysis workflow

Section 2.2.2 describes averaging the final 15 ps of each temperature stage. I use the sample command for that calculation. To compare with the printed MD coefficients in Table 1, I use the figure command with the original notebook’s whole-stage averages and `--legacy-rounding`.

| Command | Samples I average | Lattice reference at 300 K | Purpose |
| --- | --- | --- | --- |
| `python generate_paper_figures.py` | Whole constant-temperature stage | Fitted value | Figures and composition-dependent coefficients |
| `python thermal_data_analysis.py` | Final 15 ps of each stage | Measured mean | Sample-level analysis and fits for each composition |

A constant-temperature stage is a **plateau**. A picosecond, written **ps**, is one trillionth of a second. By default, I retain full numerical precision. The figure command's `--legacy-rounding` option applies the original intermediate rounding.

To run the sample analysis:

```bash
python thermal_data_analysis.py
```

I write `samples.csv`, `plateau_summary.csv`, `fits.csv`, and `manifest.json` into `results/`. The default analysis produces 57,730 sample rows, 115 plateau summaries, and 10 fits. The [output guide](docs/OUTPUTS.md) explains how to read these files.

To explore whole-plateau averaging while keeping the sample workflow's measured reference:

```bash
python thermal_data_analysis.py --window-ps 0 --output-dir results/full_plateaus
```

I record the window and reference choices with each run. The [methods guide](docs/REPRODUCIBILITY.md) explains their effect on the results.

## Follow the research files

I keep the original simulation records in `Thermal_exp_3_con_0_barr/`. Each composition folder holds the LAMMPS setup, heating instructions, and logs. Its README identifies the composition and explains those files.

I use `TiCN-2NN-MEAM-Thermal-Expansion` as the distribution name and `ticn_analysis` for Python imports. The two top-level Python scripts provide command-line access to that library. For an interactive walkthrough, I open [analysis.ipynb](analysis.ipynb) in Jupyter from the repository root and run the cells in order.

I keep the archived sample table in `tests/fixtures/archive_samples.csv` as an independent regression reference. For spreadsheet work, I use the freshly generated CSVs in `results/`.

I explain the physical model in [MD_BACKGROUND.md](docs/MD_BACKGROUND.md), including the 4096-atom cubic cell, NPT temperature and pressure controls, and the conversion from box volume to lattice parameter. The [documentation index](docs/README.md) gives a reading order for the full method.

## Check or extend the code

I run the numerical and workflow checks from the repository root:

```bash
python -m unittest discover -s tests -v
```

For command options:

```bash
python thermal_data_analysis.py --help
python generate_paper_figures.py --help
```

I describe the test coverage in [tests/README.md](tests/README.md) and the development setup in [CONTRIBUTING.md](CONTRIBUTING.md). `requirements.txt` records the checked package versions; `pyproject.toml` defines the installable library and command-line tools.

## Cite the research

Please cite **Thermal expansion of the titanium carbonitride system by molecular dynamics simulations and X-ray diffraction**, by Alexander Araya-Barr, Griselda García, Carlos Espinoza, and Esteban Ramos-Moore, *Results in Engineering* **28** (2025), 107935. [DOI](https://doi.org/10.1016/j.rineng.2025.107935).

For the interatomic model, please also cite Araya-Barr et al., *Computational Materials Science* **231** (2024), 112615, [DOI](https://doi.org/10.1016/j.commatsci.2023.112615).

I include machine-readable citation details in [CITATION.cff](CITATION.cff).
