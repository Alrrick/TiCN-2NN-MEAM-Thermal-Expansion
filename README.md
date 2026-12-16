# TiCN-2NN-MEAM-Thermal-Expansion

[![Paper DOI](https://img.shields.io/badge/DOI-10.1016%2Fj.rineng.2025.107935-blue)](https://doi.org/10.1016/j.rineng.2025.107935)
[![Python checks](https://github.com/Alrrick/TiCN-2NN-MEAM-Thermal-Expansion/actions/workflows/ci.yml/badge.svg)](https://github.com/Alrrick/TiCN-2NN-MEAM-Thermal-Expansion/actions/workflows/ci.yml)

**In the five simulated crystals, nitrogen-rich compositions expanded more per degree.**
In molecular dynamics (MD) simulations from 300 to 2500 K, the average
linear expansion coefficient rose from 6.97 × 10⁻⁶ K⁻¹ for titanium carbide
(TiC) to 8.89 × 10⁻⁶ K⁻¹ for titanium nitride (TiN). This trend helps
engineers choose a coating that expands at a similar rate to the material
beneath it. A large mismatch can cause the coating to crack or peel during
repeated heating and cooling.

This repository contains Alexander Araya-Barr’s LAMMPS inputs, logs and
Python analysis for the [thermal expansion study](https://doi.org/10.1016/j.rineng.2025.107935).
The saved logs contain all the simulation data needed to generate the plots.

**[Download the results](https://github.com/Alrrick/TiCN-2NN-MEAM-Thermal-Expansion/releases/tag/v0.1.0)** ·
**[Generate the plots](#quick-start)** ·
**[Choose a composition](#choose-a-composition)** ·
**[Run a simulation](docs/REPRODUCIBILITY.md#use-the-lammps-inputs-as-a-simulation-template)**

## How the simulations measure thermal expansion

LAMMPS calculated the forces between atoms using the
[Ti–C–N potential](https://github.com/Alrrick/TiCN-2NN-MEAM) developed by
Araya-Barr and colleagues. The model uses the second-nearest-neighbor
modified embedded-atom method (2NN MEAM).

Each simulation heated a cubic crystal of 4,096 atoms in steps of 100 K
at a target pressure of 0 bar. The **lattice parameter** is the edge length
of one repeating crystal cell. Eight cells span each side of the box, so
the analysis takes the cube root of the recorded volume and divides by eight.

The slope of a straight line fitted to lattice parameter versus temperature gives
the change in length per kelvin. Dividing that slope by the lattice parameter
at 300 K gives the average linear expansion coefficient. Across the five
compositions, the simulated coefficients differed from experimental
literature values by **2.83% on average** (Table 1).

A quadratic fit also estimates how the expansion rate changes with
temperature. The coefficient of temperature squared differed from
literature values by **59% on average** (Table 2). Although the simulations
predicted this curvature less accurately, the quadratic term contributed
little to the overall lattice parameter over the study range. The paper
therefore recommends [linear equations](docs/README.md#estimate-expansion-from-composition)
for estimating lattice size and average expansion.

## Find a result from the paper

Open `paper_figures/` in the results download or `results/paper_figures/` after
[running the analysis](#quick-start).
Each plot has a PNG and a PDF copy. The CSV files contain the plotted values.

| In the paper | Quantity or calculation | Where to look |
| --- | --- | --- |
| Fig. 1b | Heating ramps and constant-temperature stages | `figure_01b_heating_schedule.png` and the [LAMMPS inputs](Thermal_exp_3_con_0_barr/README.md) |
| Fig. 5 | Lattice parameter at each temperature | `figure_05_lattice_parameter.png` and `summary_data.csv` |
| Table 1 and Fig. 6 | Linear fits and average expansion | `figure_06_linear_coefficients.png` and `linear_df.csv` |
| Eqs. (4) and (5) | How the linear fit coefficients vary with carbon content | Linear rows in `composition_fits.csv` |
| Table 2 and Fig. 7 | Curvature of the lattice parameter versus temperature | `figure_07_quadratic_coefficients.png` and `quadratic_df.csv` |

Other contributors performed the high-temperature X-ray diffraction
(HT-XRD) analysis. Figure 5 compares the simulations with their TiC and
TiN measurements from 323.15 to 873.15 K. The [comparison data guide](ticn_analysis/data/README.md)
explains how these measurements and the literature values enter the paper.

## Choose a composition

In TiCₓN₁₋ₓ, `x` is the fraction of carbon among the carbon and nitrogen
atoms. Cases A–E follow the labeling in the [potential study](https://github.com/Alrrick/TiCN-2NN-MEAM#choose-a-composition).
The last column gives the MD values from Table 1.

| Case and material | x | Average linear expansion coefficient (10⁻⁶ K⁻¹) |
| --- | ---: | ---: |
| [A · TiC](Thermal_exp_3_con_0_barr/A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | 6.9696 |
| [B · TiC₀.₇₅N₀.₂₅](Thermal_exp_3_con_0_barr/B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | 8.0430 |
| [C · TiC₀.₅N₀.₅](Thermal_exp_3_con_0_barr/C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | 8.5111 |
| [D · TiC₀.₂₅N₀.₇₅](Thermal_exp_3_con_0_barr/D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | 8.7606 |
| [E · TiN](Thermal_exp_3_con_0_barr/E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | 8.8855 |

For example, at the average rate for TiN, a freely expanding length of
1 m would grow by about 0.89 mm over a 100 K rise.

## Quick start

Open a terminal in the folder containing [requirements.txt](requirements.txt).
Use Python 3.10 or 3.12. On Linux or macOS, run these commands to set
up Python and make the four plots.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python generate_paper_figures.py
```

Open `results/paper_figures/figure_05_lattice_parameter.png` first.
Follow one composition from left to right to see how its lattice parameter
changes as the crystal heats. You can also work through the plots in
[the Jupyter notebook](analysis.ipynb).

### Compare with the printed tables

The original notebook averaged each full constant-temperature stage,
or plateau, and used the fitted lattice parameter at 300 K as the
reference. The figure command keeps full precision by default. To apply
the original intermediate rounding, run this command and open
`results/paper_legacy/linear_df.csv`.

```bash
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

### Follow the averaging method in Section 2.2.2

For the final 15 picoseconds (ps) of each plateau and a measured mean
at 300 K as the reference, run the sample analysis.

```bash
python thermal_data_analysis.py
```

Under `results/`, the sample command saves all 57,730 readings in `samples.csv`, the 115 plateau
means in `plateau_summary.csv` and 10 fits in `fits.csv`. Each command
writes its settings and input fingerprints to `manifest.json` in its
output folder.

To see the effect of the averaging window alone, keep the measured
reference and repeat the analysis with whole plateaus.

```bash
python thermal_data_analysis.py --window-ps 0 --output-dir results/full_plateaus
```

## Explore the repository

- [Simulation archive](Thermal_exp_3_con_0_barr/README.md) links each composition to its LAMMPS log.
- [Guides](docs/README.md) cover the [physical model](docs/MD_BACKGROUND.md), [averaging and fitting](docs/REPRODUCIBILITY.md), [figures](docs/FIGURES.md) and [output tables](docs/OUTPUTS.md).
- [Python source](ticn_analysis/README.md) shows how the analysis reads the logs and fits the data.
- [Tests](tests/README.md), [contributing guide](CONTRIBUTING.md) and [GitHub workflow](.github/workflows/README.md) describe the checks on the analysis.
- [Other materials](docs/OTHER_MATERIALS.md) explains how to adapt the simulations to another crystal.

## Cite the paper

A. Araya-Barr, G. García, C. Espinoza and E. Ramos-Moore.
[Thermal expansion of the titanium carbonitride system by molecular dynamics simulations and X-ray diffraction](https://doi.org/10.1016/j.rineng.2025.107935).
*Results in Engineering* **28** (2025), 107935.

Please cite the paper when using this analysis. Reference managers can read
the [citation metadata](CITATION.cff). For the potential, please also cite the
[2NN MEAM paper](https://doi.org/10.1016/j.commatsci.2023.112615).
