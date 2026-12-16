# TiCN-2NN-MEAM-Thermal-Expansion

## Check a result from the paper

To follow Fig. 5, [make the plots](../README.md#quick-start) and open
[case C](../Thermal_exp_3_con_0_barr/C-Ti%28C0.5%2CN0.5%29/README.md).
This crystal has equal amounts of carbon and nitrogen. Below I use it
to show why the value in Table 1 differs from the estimate in Eq. (5).

| Goal | Guide |
| --- | --- |
| Convert box volume to a lattice parameter | [Molecular dynamics and the 2NN MEAM model](MD_BACKGROUND.md) |
| Repeat the calculation or prepare a new simulation | [LAMMPS settings, averaging and fits](REPRODUCIBILITY.md) |
| Plot Figs. 1b and 5–7 and interpret the error bars | [Figures](FIGURES.md) |
| Find the units and column names in each CSV | [Output tables](OUTPUTS.md) |
| Study another crystal | [Choosing a potential and testing the model](OTHER_MATERIALS.md) |

## Estimate expansion from composition

In [Section 4.1 of the paper](https://doi.org/10.1016/j.rineng.2025.107935), I first fit a straight line to the lattice parameter at each composition. I then fit the resulting coefficients against the carbon fraction `x`. Here `x = 0` means TiN and `x = 1` means TiC. I use temperature `T` in kelvin from 300 to 2500 K.

These are the central estimates from Equations (4) and (5). The paper gives the associated error terms.

```text
a(x,T) = 0.4236 + 0.0078 x + (3.8865 − 0.7192 x) × 10⁻⁶ T   [nm]
α_av(x) = (9.1438 − 1.8198 x) × 10⁻⁶                        [K⁻¹]
```

For equal amounts of carbon and nitrogen, I set `x = 0.5`. Equation (5) gives **8.2339 × 10⁻⁶ K⁻¹**. Table 1 gives **8.5111 × 10⁻⁶ K⁻¹** for that same composition. The equation estimates the trend across all five compositions. The table gives the fit to the individual simulation.

## Trace a paper result to its files

I run the [figure command with the original rounding](../README.md#compare-with-the-printed-tables) and open `results/paper_legacy/`.

| Paper result | What I inspect |
| --- | --- |
| Figure 1b | I compare the heating schedule with the ramps and plateaus in the [LAMMPS inputs](../Thermal_exp_3_con_0_barr/README.md). |
| Figure 5 | I use `summary_data.csv` to compare simulated lattice parameters with the [experimental points](../ticn_analysis/data/README.md). |
| Table 1 and Figure 6 | I read the five MD values of `alpha` in `linear_df.csv`. The linear rows of `composition_fits.csv` give the coefficients for Equations (4) and (5). |
| Table 2 and Figure 7 | I compare `a_2` in `quadratic_df.csv` with the literature series to see how well the model captures curvature. |

I keep `manifest.json` with the tables so I can check the averaging window, reference value, rounding choice, and fingerprints of the inputs and [analysis code](../ticn_analysis/README.md).

[Repository guide](../README.md)
