# TiC₀.₂₅N₀.₇₅: LAMMPS run v1

I use this folder for the TiC₀.₂₅N₀.₇₅ composition, with carbon fraction `x = 0.25` in TiCₓN₁₋ₓ. The run contains 4096 atoms in a periodic 8 × 8 × 8 conventional-cell box.

## Read this run

- [temp_code.inp](temp_code.inp): I define the simulation setup, structure and potential filenames, initial velocities, and output settings here.
- [temperature_curve.inp](temperature_curve.inp): I define the settling stages, 100 K heating increments, and 50 ps ramps and plateaus here.
- [temp_v1.log](temp_v1.log): I read the full thermodynamic record from this file.
- [log.lammps](log.lammps): I retain the LAMMPS version and startup commands here.

The Python workflow reads `temp_v1.log` alongside the other compositions and selects the plateaus from 300 to 2500 K. In the generated sample tables, I identify this run as `D-Ti(C0.25,N0.75)`.

From the repository root, I run `python thermal_data_analysis.py` to calculate the sample and plateau tables. I use `python generate_paper_figures.py` to compare this composition with the complete series.

[Return to the simulation archive](../README.md), read the [methods guide](../../docs/REPRODUCIBILITY.md), or open the [repository guide](../../README.md).
