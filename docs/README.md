# TiCN-2NN-MEAM-Thermal-Expansion

## Follow a calculation from the paper

Here I explain how I used the volume recorded by LAMMPS to calculate
the expansion coefficients in our paper. You can follow the calculation
for any of the [five compositions](../Thermal_exp_3_con_0_barr/README.md).

For a first example, try [case C](../Thermal_exp_3_con_0_barr/C-Ti%28C0.5%2CN0.5%29/README.md).
This crystal contains equal amounts of carbon and nitrogen. You can
[plot its lattice parameter](../README.md#quick-start) in Fig. 5, then
compare the result in Table 1 with the estimate from Eq. (5) below.

| Goal | Guide |
| --- | --- |
| Convert box volume to a lattice parameter | [Molecular dynamics and the 2NN MEAM model](MD_BACKGROUND.md) |
| Repeat the calculation or prepare a new simulation | [LAMMPS settings, averaging and fits](REPRODUCIBILITY.md) |
| Plot Figs. 1b and 5–7 and interpret the error bars | [Figures](FIGURES.md) |
| Find the units and column names in each CSV | [Output tables](OUTPUTS.md) |
| Study another crystal | [Choosing a potential and testing the model](OTHER_MATERIALS.md) |

## Estimate expansion from composition

For each composition, I fitted a line to the lattice parameter as a
function of temperature. I then fitted the resulting coefficients against
the carbon fraction `x`. This second step lets you estimate expansion
between the five compositions I simulated.

Use `x = 0` for TiN, `x = 1` for TiC and a temperature `T` between 300
and 2500 K. These are the central estimates from Eqs. (4) and (5).
[Section 4.1 of our paper](https://doi.org/10.1016/j.rineng.2025.107935)
gives the corresponding uncertainties.

```text
a(x,T) = 0.4236 + 0.0078 x + (3.8865 − 0.7192 x) × 10⁻⁶ T   [nm]
α_av(x) = (9.1438 − 1.8198 x) × 10⁻⁶                        [K⁻¹]
```

For case C, substituting `x = 0.5` into Eq. (5) gives **8.2339 × 10⁻⁶ K⁻¹**.
In Table 1, I obtained **8.5111 × 10⁻⁶ K⁻¹** from the simulation of case C
alone. The two values differ because Eq. (5) follows the trend across
all five compositions.

## Trace a paper result to its files

Run the [figure command with the original rounding](../README.md#compare-with-the-printed-tables) and open `results/paper_legacy/`.

| Paper result | Where to look |
| --- | --- |
| Figure 1b | Compare the heating schedule with the ramps and plateaus in the [LAMMPS inputs](../Thermal_exp_3_con_0_barr/README.md). |
| Figure 5 | Use `summary_data.csv` to compare simulated lattice parameters with the [experimental points](../ticn_analysis/data/README.md). |
| Table 1 and Figure 6 | Read the five MD values of `alpha` in `linear_df.csv`. The linear rows of `composition_fits.csv` give the coefficients for Equations (4) and (5). |
| Table 2 and Figure 7 | Compare `a_2` in `quadratic_df.csv` with the literature series to see how well the model captures curvature. |

Keep `manifest.json` with the tables to verify the averaging window, reference value, rounding choice, and fingerprints of the inputs and [analysis code](../ticn_analysis/README.md).

[Repository guide](../README.md)
