# Experimental and literature data for Figures 5–7

Here I share the two tables I used to compare my LAMMPS results with
measurements from our paper and earlier studies. I kept the numerical
values and source labels from the original notebook.

## Follow the experimental points in Figure 5

Other contributors performed the high-temperature X-ray diffraction
(HT-XRD) analysis. I used the lattice parameters they reported for TiC
and TiN as comparison points in Fig. 5.

In [experimental.csv](experimental.csv), you’ll find 12 measurements for
each material from 323.15 to 873.15 K. The lattice parameter and its
reported spread are in Å. I used 1 K for the horizontal error bars.
Because the first measurement was at 323.15 K, the experimental fit
extends slightly below the measured range to estimate the reference at 300 K.

## Compare the coefficients in Figures 6 and 7

In [literature.csv](literature.csv), the `carbon_fraction` column gives `x` in
TiCₓN₁₋ₓ. To read the `value` column, check the corresponding entry in
`coefficient`. I used the same scales as in the paper.

| Coefficient | Quantity | Unit |
| --- | --- | --- |
| `a_0` | Intercept | nm |
| `a_1` | Coefficient of temperature | 10⁻⁶ nm/K |
| `a_2` | Coefficient of temperature squared | 10⁻⁹ nm/K² |
| `alpha` | Average linear expansion coefficient | 10⁻⁶ K⁻¹ |

The five sources cited in the notebook are Wokulska (1998), Matsuda (2013), Saringer (2019), Aigner (1994), and Lengauer (2018). The Aigner and Lengauer series share the recorded `a_1` and `a_2` values. The paper’s bibliography gives the full references.

## How to read the percentages in the paper

To compare the average expansion coefficients with earlier studies,
read the `MD/Ref.` and `Exp./Ref.` rows of Table 1. The mean difference
from the literature was **2.83%** for my simulations and **8.11%** for
the experimental series in our paper.

To compare the simulations directly with the HT-XRD measurements, use
the `MD/Exp.` rows. The differences were **4.09% for TiC** and **11% for
TiN**. The simulations covered a wider temperature range than the measurements.

In Table 2, the **59%** average difference from the literature refers
to `a_2` alone. To calculate the lattice parameter at a given temperature,
you need all three terms of the quadratic fit.

Each figure run records the SHA-256 fingerprints of both CSV files in
`manifest.json` so you can identify the exact data used for the plots.

[Our paper](https://doi.org/10.1016/j.rineng.2025.107935) · [Python analysis](../README.md) · [Repository guide](../../README.md)
