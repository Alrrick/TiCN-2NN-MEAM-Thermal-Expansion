# How I study thermal expansion in titanium carbonitride

I share the code and saved simulation results from my research on titanium carbonitride, or TiCN. When I heat this material, the distance between its atoms changes. I use computer simulations and X-ray measurements to study that change. We call it **thermal expansion**.

In this guide, I show you how to run the analysis and make the figures supported by these files. You do not need to run a new simulation or install LAMMPS to get started.

My paper is **Thermal expansion of the titanium carbonitride system by molecular dynamics simulations and X-ray diffraction**, by Alexander Araya-Barr, Griselda García, Carlos Espinoza, and Esteban Ramos-Moore, *Results in Engineering* **28** (2025), 107935. [Read the paper](https://doi.org/10.1016/j.rineng.2025.107935).

## Start here: make the figures

I suggest starting with the figures. This lets you see the results before looking closely at the calculations.

You need Python 3.10 or newer. The commands below use a Linux or macOS terminal. Open a terminal **inside this repository's main folder**. You should see `requirements.txt` and `generate_paper_figures.py` there.

**1. Create a separate Python environment.** I use this to keep the project's packages separate from other Python projects.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**2. Install the packages.** This step needs an internet connection unless the packages are already available on your computer.

```bash
python -m pip install -r requirements.txt
```

**3. Make the figures.**

```bash
python generate_paper_figures.py
```

**4. Open `results/paper_figures/` in your file manager.** You should find four plots, each saved as a PNG image and a PDF:

| Figure | What I show |
| --- | --- |
| 1b | How I increase the temperature during a simulation |
| 5 | How the size of the crystal's repeating unit changes with temperature |
| 6 | Results from fitting straight lines to the data |
| 7 | Results from fitting curves to the data |

I also save tables as CSV files, which you can open in a spreadsheet program. The file `analysis_report.txt` contains the printed calculations.

I cannot generate Figures 1a and 2–4 from this folder yet. I still need the original atomic structure and the detailed X-ray data. My [figure guide](docs/FIGURES.md) explains what is available and what is missing.

## Run the sample analysis

I include a second command for studying the saved simulation measurements:

```bash
python thermal_data_analysis.py
```

This command reads the simulation logs, calculates average values, and fits lines and curves. It saves three data tables plus a provenance manifest in `results/`:

| File | What you can learn from it |
| --- | --- |
| `samples.csv` | Individual measurements from each constant-temperature stage |
| `plateau_summary.csv` | The average and spread of measurements at each temperature |
| `fits.csv` | The numbers that describe each fitted line or curve |
| `manifest.json` | Settings, input/source hashes, package versions, and Git revision when available |

A **plateau** is a stage where I keep the target temperature constant. This command uses the last 15 picoseconds of each plateau. A picosecond, written **ps**, is one trillionth of a second.

**My two commands use different analysis choices.** The figure command uses the whole plateau and a fitted reference value at 300 K. It retains full precision internally; add `--legacy-rounding` to reproduce the original intermediate rounding. The sample-analysis command uses the final 15 ps and a measured reference value. I explain these choices in the [reproduction guide](docs/REPRODUCIBILITY.md). They produce slightly different results.

To average the whole plateau with the sample-analysis command, use:

```bash
python thermal_data_analysis.py --window-ps 0 --output-dir results/full_plateaus
```

This changes the averaging window, but it keeps the measured reference value. It does not make every calculation identical to the notebook.

## Understand the main terms

| Term | What I mean |
| --- | --- |
| Molecular dynamics, or MD | A simulation that calculates how atoms move over time |
| LAMMPS | The program I used to run the atomic simulations |
| Lattice parameter | The size of a repeating unit in a crystal |
| Composition | The amounts of carbon and nitrogen in the material |
| Fit | A line or curve chosen to follow the data as closely as possible |
| Expansion coefficient | A number that describes how much a material expands for each degree of heating |
| K | Kelvin, the temperature unit used here; 300 K is about 27 °C |
| Å and nm | Small units of length: 10 angstroms (Å) equal 1 nanometer (nm) |

I studied five compositions, from pure TiC to pure TiN. In the formula TiCₓN₁₋ₓ, `x` is the carbon fraction among the carbon and nitrogen atoms. For example, `x = 0.75` means 75% carbon and 25% nitrogen on those sites.

## Find your way around the files

| File or folder | How I use it |
| --- | --- |
| `generate_paper_figures.py` | Run the figure calculations without opening Jupyter |
| `Paper2_Analysis.ipynb` | An explanatory notebook calling the shared library |
| `ticn_analysis/` | Tested parsing, fitting, plotting, and command-line implementation |
| `ticn_analysis/data/` | Experimental and literature tables with provenance and units |
| `thermal_data_analysis.py` | Read logs and explore the averaging choices |
| `Thermal_exp_3_con_0_barr/` | Saved logs and LAMMPS instructions for the five compositions |
| `requirements.txt` | Python packages needed to run the code |
| `tests/` | Checks for the analysis calculations |
| `docs/OTHER_MATERIALS.md` | My guide to adapting the analysis to another material |

I keep the two old CSV files as original records. Their composition names contain commas that can confuse spreadsheet readers. **Use the new CSV files in `results/`**, where I have fixed that formatting. Despite its name, `Exp3-0barr.csv` contains simulation samples, not experimental data.

## If a command does not work

- **Python cannot find a script:** open the terminal in the repository's main folder.
- **A Python package is missing:** activate `.venv` and run the package-install command again.
- **No plot window appears:** the figure command saves files instead of opening windows. Look in `results/paper_figures/`.
- **You need to see the available settings:** run `python thermal_data_analysis.py --help`.

To run the analysis checks, use:

```bash
python -m unittest discover -s tests -v
```

Development setup and automated checks are described in [CONTRIBUTING.md](CONTRIBUTING.md).

I list the checked package versions in `requirements.txt`. These describe the current working setup, not the exact Python setup used during the original research.

## Cite and share the work

Please cite my paper when using this research. If you use the interaction model, also cite our potential paper: Araya-Barr et al., *Computational Materials Science* **231** (2024), 112615, [DOI](https://doi.org/10.1016/j.commatsci.2023.112615). I include citation details in `CITATION.cff`.

I have not yet included a software or data license. The paper's license does not automatically cover the code or interaction-model files.

I keep `Paper_2.pdf` as a local reading copy and exclude it with `.gitignore`. I still need to check the actual Git history before sharing the repository. My [release notes](docs/REPRODUCIBILITY.md#before-i-publish) explain that check.
