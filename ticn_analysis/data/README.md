# Comparison data and units

These tables preserve the experimental and literature values from the original notebook. Figures 5–7 compare them with the LAMMPS results.

Alexander Araya-Barr performed the simulations and analyzed their thermal expansion. Other contributors performed the X-ray diffraction (XRD) analysis.

- `experimental.csv` contains 12 TiC and 12 TiN lattice measurements from 323.15 to 873.15 K. The fit covers the measured range. The fitted 300 K reference lies just below the first measurement. Temperature is in K. The lattice parameter and its supplied spread are in Å. The plots retain the original 1 K temperature-error convention.
- `literature.csv` contains the comparison series for Figures 6 and 7. Carbon fraction `x` describes TiCₓN₁₋ₓ. The units are nm for `a_0`, 10⁻⁶ nm/K for `a_1`, 10⁻⁹ nm/K² for `a_2`, and 10⁻⁶ K⁻¹ for `alpha`.

The five sources cited in the notebook are Wokulska (1998), Matsuda (2013), Saringer (2019), Aigner (1994), and Lengauer (2018). The Aigner and Lengauer series share the recorded `a_1` and `a_2` values. The paper’s bibliography gives the full references.

## How to read the percentages in the paper

Tables 1 and 2 use different rows for different comparisons. Table 1 compares the average linear expansion coefficient with earlier studies. The mean difference is **2.83%** for the simulations (`MD/Ref.`) and **8.11%** for the paper’s experimental series (`Exp./Ref.`).

For a direct comparison between the simulations and the paper’s HT-XRD measurements, see the `MD/Exp.` rows instead. Table 1 reports differences of **4.09% for TiC** and **11% for TiN**. The two methods cover different temperature intervals.

In Table 2, the **59%** figure is the average difference between the simulated and literature values of `a_2`, the coefficient of temperature squared. It measures disagreement in curvature. The change in lattice size depends on all three terms of the quadratic fit.

The comparison rows appear in Araya-Barr et al., *Results in Engineering* **28** (2025), 107935, [DOI](https://doi.org/10.1016/j.rineng.2025.107935).

Each figure run records the SHA-256 fingerprints of both tables in `manifest.json`, linking the plotted results to the exact input files.

[Return to the analysis library](../README.md) or the [repository guide](../../README.md).
