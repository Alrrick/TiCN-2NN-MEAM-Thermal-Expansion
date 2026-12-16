# Comparison data and units

I use these tables to place the LAMMPS results alongside experimental and literature values reported in the paper. I transferred the numerical values unchanged from my original analysis notebook.

Other contributors performed the XRD analysis. My contribution documented in this repository is the molecular-dynamics simulation and thermal-expansion analysis.

- `experimental.csv` contains 12 TiC and 12 TiN lattice measurements from 323.15 to 873.15 K. I fit these points over their measured range. The fitted 300 K reference lies just below the first measurement. Temperature is in K; lattice parameter and its supplied spread are in Å. I retain the original 1 K temperature-error convention in the plots.
- `literature.csv` contains the comparison series for Figures 6 and 7. Carbon fraction `x` describes TiCₓN₁₋ₓ. The units are nm for `a_0`, 10⁻⁶ nm/K for `a_1`, 10⁻⁹ nm/K² for `a_2`, and 10⁻⁶ K⁻¹ for `alpha`.

I preserve the source labels from the notebook: Wokulska (1998), Matsuda (2013), Saringer (2019), Aigner (1994), and Lengauer (2018). The Aigner and Lengauer series share the recorded `a_1` and `a_2` values. I use the paper's bibliography for the full references.

## How I read the percentages in the paper

Tables 1 and 2 use different rows for different comparisons. In Table 1, I compare the average linear expansion coefficient with earlier studies. The mean difference is **2.83%** for my simulations (`MD/Ref.`) and **8.11%** for the paper’s experimental series (`Exp./Ref.`).

For a direct comparison between my simulations and the paper’s HT-XRD measurements, I read the `MD/Exp.` rows instead. Table 1 reports differences of **4.09% for TiC** and **11% for TiN**. The two methods cover different temperature intervals.

In Table 2, the **59%** figure is the average difference between the simulated and literature values of `a_2`, the coefficient of temperature squared. It measures disagreement in curvature. The change in lattice size depends on all three terms of the quadratic fit.

I use the comparison rows in Araya-Barr et al., *Results in Engineering* **28** (2025), 107935, [DOI](https://doi.org/10.1016/j.rineng.2025.107935).

Each figure run records the SHA-256 fingerprints of both tables in `manifest.json`, linking the plotted results to the exact input files.

[Return to the analysis library](../README.md) or the [repository guide](../../README.md).
