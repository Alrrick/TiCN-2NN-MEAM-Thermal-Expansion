# TiCN-2NN-MEAM-Thermal-Expansion

[![Paper DOI](https://img.shields.io/badge/DOI-10.1016%2Fj.rineng.2025.107935-blue)](https://doi.org/10.1016/j.rineng.2025.107935)
[![Python checks](https://github.com/Alrrick/TiCN-2NN-MEAM-Thermal-Expansion/actions/workflows/ci.yml/badge.svg)](https://github.com/Alrrick/TiCN-2NN-MEAM-Thermal-Expansion/actions/workflows/ci.yml)

My coauthors and I studied how the carbon-to-nitrogen ratio affects the
thermal expansion of cubic titanium carbonitride (TiCₓN₁₋ₓ). I used
our 2NN MEAM potential in LAMMPS to simulate five compositions from
titanium carbide (TiC) to titanium nitride (TiN). Over the range from
**300 to 2500 K**, the nitrogen-rich crystals expanded more per degree.

Here I share the LAMMPS inputs, simulation logs, Python code and data
behind [our paper](https://doi.org/10.1016/j.rineng.2025.107935).
You can reproduce Figures 1b and 5–7 directly from the saved logs and
comparison tables. If you want to work with the results in a spreadsheet,
download the CSV files together with the figures.

**[Download the results](https://github.com/Alrrick/TiCN-2NN-MEAM-Thermal-Expansion/releases/tag/v0.1.0)** ·
**[Generate the plots](#quick-start)** ·
**[Choose a composition](#choose-a-composition)** ·
**[Run a simulation](docs/REPRODUCIBILITY.md#use-the-lammps-inputs-as-a-simulation-template)**

## How I calculated thermal expansion

I used the [Ti–C–N potential](https://github.com/Alrrick/TiCN-2NN-MEAM)
that my coauthors and I developed in an earlier study. It describes how
atoms interact through the second-nearest-neighbor modified embedded-atom
method (2NN MEAM). I used the same parameters for all five compositions.

In each molecular dynamics (MD) simulation, I heated a crystal of 4,096
atoms in steps of 100 K at a target pressure of 0 bar. LAMMPS recorded
the volume of the crystal as it expanded. From each volume I calculated
the **lattice parameter**, the edge length of one repeating cubic cell.
Eight cells span each side of the simulation box, so I took the cube
root of the volume and divided by eight.

I fitted a straight line to the lattice parameter as a function of
temperature. Its slope gives the increase in length per kelvin. Dividing
the slope by the lattice parameter at 300 K gives the **average linear
expansion coefficient**. The simulated coefficients differed from values
in the experimental literature by **2.83% on average** (Table 1).

I also fitted a quadratic curve to see how the expansion rate changed
with temperature. The coefficient of temperature squared differed from
literature values by **59% on average** (Table 2). Although the simulations
captured this curvature less accurately, the quadratic term had little
effect on the overall lattice parameter. In the paper, we give
[linear equations](docs/README.md#estimate-expansion-from-composition)
you can use to estimate lattice size and average expansion for a given
carbon fraction.

## Find a result from the paper

If you have the paper open, use the table below to find each plot and
the values behind it. I saved the plots in PNG and PDF formats and the
data in CSV files. Open `paper_figures/` in the download or
`results/paper_figures/` after [running the analysis](#quick-start).

| In the paper | Quantity or calculation | Where to look |
| --- | --- | --- |
| Fig. 1b | Heating ramps and constant-temperature stages | `figure_01b_heating_schedule.png` and the [LAMMPS inputs](Thermal_exp_3_con_0_barr/README.md) |
| Fig. 5 | Lattice parameter at each temperature | `figure_05_lattice_parameter.png` and `summary_data.csv` |
| Table 1 and Fig. 6 | Linear fits and average expansion | `figure_06_linear_coefficients.png` and `linear_df.csv` |
| Eqs. (4) and (5) | How the linear fit coefficients vary with carbon content | Linear rows in `composition_fits.csv` |
| Table 2 and Fig. 7 | Curvature of the lattice parameter versus temperature | `figure_07_quadratic_coefficients.png` and `quadratic_df.csv` |

In Fig. 5, I compared the simulated lattice parameters with the TiC and
TiN measurements reported in our paper. Other contributors performed
the high-temperature X-ray diffraction (HT-XRD) analysis. Their measurements
cover 323.15 to 873.15 K. The [comparison data guide](ticn_analysis/data/README.md)
explains how to distinguish these results from the literature values in
Tables 1 and 2.

## Choose a composition

In TiCₓN₁₋ₓ, `x` is the fraction of carbon among the carbon and nitrogen
atoms. At `x = 0.5`, the crystal contains equal numbers of both.
I kept the case letters A–E from our [potential study](https://github.com/Alrrick/TiCN-2NN-MEAM#choose-a-composition)
so you can follow the same composition across both repositories.
The last column gives the MD results from Table 1.

| Case and material | x | Average linear expansion coefficient (10⁻⁶ K⁻¹) |
| --- | ---: | ---: |
| [A · TiC](Thermal_exp_3_con_0_barr/A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | 6.9696 |
| [B · TiC₀.₇₅N₀.₂₅](Thermal_exp_3_con_0_barr/B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | 8.0430 |
| [C · TiC₀.₅N₀.₅](Thermal_exp_3_con_0_barr/C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | 8.5111 |
| [D · TiC₀.₂₅N₀.₇₅](Thermal_exp_3_con_0_barr/D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | 8.7606 |
| [E · TiN](Thermal_exp_3_con_0_barr/E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | 8.8855 |

For a coating, the choice of composition matters because the coating
and the material beneath it can expand at different rates. You can use
these coefficients to compare their expected changes in length. For
example, at the average rate for TiN, a freely expanding length of 1 m
would grow by about 0.89 mm over a 100 K rise.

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

In the original notebook, I averaged each full constant-temperature
stage, or plateau, and used the fitted lattice parameter at 300 K as
the reference. The figure command keeps full precision by default.
To reproduce the intermediate rounding I used for Table 1, run the
command below and open `results/paper_legacy/linear_df.csv`.

```bash
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

### Follow the averaging method in Section 2.2.2

To examine the crystal after it has had time to settle, you can average
the last 15 picoseconds (ps) of each plateau. For this calculation I use
the mean measured during the 300 K plateau as the reference.

```bash
python thermal_data_analysis.py
```

In `results/`, you’ll find all 57,730 readings in `samples.csv`, the 115
plateau means in `plateau_summary.csv` and 10 fits in `fits.csv`.
I include a `manifest.json` file with each analysis so you can check
which inputs and settings produced the results.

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

If you use this analysis, please cite our paper. I include
[citation metadata](CITATION.cff) for reference managers.
If you use the potential, please also cite our
[2NN MEAM paper](https://doi.org/10.1016/j.commatsci.2023.112615).
