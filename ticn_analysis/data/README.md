# Data provenance and units

These tables were extracted without changing the values from the original
`Paper2_Analysis.ipynb` during the library refactor. They are processed values,
not raw diffraction data or newly verified literature transcriptions.

- `experimental.csv`: 12 TiC and 12 TiN measurements from the notebook's
  experimental-data cell. Temperature is K; lattice parameter and its supplied
  standard deviation are Å. The original plotting convention assumes 1 K
  temperature error. These estimates have not been independently reconstructed.
- `literature.csv`: comparison series from the notebook's Figures 6 and 7.
  `carbon_fraction` is x in TiCₓN₁₋ₓ. `a_0` is nm, `a_1` is 10⁻⁶ nm/K,
  `a_2` is 10⁻⁹ nm/K², and `alpha` is 10⁻⁶ K⁻¹. Source labels preserve the
  notebook references: Wokulska (1998), Matsuda (2013), Saringer (2019),
  Aigner (1994), and Lengauer (2018). Consult the paper bibliography for full
  citations. The identical Aigner/Lengauer a₁ and a₂ series are preserved;
  they require verification against the original publications.

The reference article is Araya-Barr et al., *Results in Engineering* 28 (2025),
107935, https://doi.org/10.1016/j.rineng.2025.107935.
Every figure run includes the SHA-256 hashes of both CSV files in its manifest.
