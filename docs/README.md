# TiCN-2NN-MEAM-Thermal-Expansion

## Methods and results

I use these guides to connect the paper's molecular-dynamics analysis with the files and commands in this repository. For installation and a first run, start with the [main README](../README.md).

## Choose a guide

| Guide | What I explain |
| --- | --- |
| [MD_BACKGROUND.md](MD_BACKGROUND.md) | Why composition affects expansion, how I model the atoms, and how volume becomes a lattice parameter |
| [REPRODUCIBILITY.md](REPRODUCIBILITY.md) | The LAMMPS settings, averaging windows, fit equations, reference choices, and calculation records |
| [FIGURES.md](FIGURES.md) | How I generate Figures 1b and 5–7 and relate the coefficients to the paper |
| [OUTPUTS.md](OUTPUTS.md) | Where I save results, what the tables contain, and which units I use |
| [OTHER_MATERIALS.md](OTHER_MATERIALS.md) | How I adapt the potential, structure, heating schedule, and analysis for another material |

## Estimate expansion from composition

In [Section 4.1 of the paper](https://doi.org/10.1016/j.rineng.2025.107935), I first fit a straight line to the lattice parameter at each composition. I then fit the resulting coefficients against the carbon fraction `x`. Here `x = 0` means TiN and `x = 1` means TiC. I use temperature `T` in kelvin from 300 to 2500 K.

These are the central estimates from Equations (4) and (5). The paper gives the associated error terms.

```text
a(x,T) = 0.4236 + 0.0078 x + (3.8865 − 0.7192 x) × 10⁻⁶ T   [nm]
α_av(x) = (9.1438 − 1.8198 x) × 10⁻⁶                        [K⁻¹]
```

For equal amounts of carbon and nitrogen, I set `x = 0.5`. Equation (5) gives **8.2339 × 10⁻⁶ K⁻¹**. Table 1 gives **8.5111 × 10⁻⁶ K⁻¹** for that same composition. The equation estimates the trend across all five compositions. The table gives the fit to the individual simulation.

## Trace a paper result to its files

I run the [figure command with the original rounding](../README.md#quick-start) and open `results/paper_legacy/`.

| Paper result | What I inspect |
| --- | --- |
| Figure 1b | I compare the heating schedule with the ramps and plateaus in the [LAMMPS inputs](../Thermal_exp_3_con_0_barr/README.md). |
| Figure 5 | I use `summary_data.csv` to compare simulated lattice parameters with the [experimental points](../ticn_analysis/data/README.md). |
| Table 1 and Figure 6 | I read the five MD values of `alpha` in `linear_df.csv`. The linear rows of `composition_fits.csv` give the coefficients for Equations (4) and (5). |
| Table 2 and Figure 7 | I compare `a_2` in `quadratic_df.csv` with the literature series to see how well the model captures curvature. |

I keep `manifest.json` with the tables so I can check the averaging window, reference value, rounding choice, and fingerprints of the inputs and [analysis code](../ticn_analysis/README.md).
