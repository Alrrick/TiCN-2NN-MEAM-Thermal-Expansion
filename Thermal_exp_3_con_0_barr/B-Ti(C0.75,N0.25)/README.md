# B · TiC₀.₇₅N₀.₂₅ from 300 to 2500 K

The simulation heated a cubic B1 crystal at a target pressure of 0 bar. The box contains
8 × 8 × 8 conventional cells and 4,096 atoms. The carbon fraction among
the carbon and nitrogen sites is `x = 0.75`.

The mean lattice parameter over the final 15 ps of each plateau was **4.30764 Å** at
the 300 K target and **4.38472 Å** at the 2500 K target. To check these
values, run [the sample analysis](../../README.md#follow-the-averaging-method-in-section-222)
and find `B-Ti(C0.75,N0.25)` in `results/plateau_summary.csv`.
Read `latt_mean` for blocks 300 and 2500.

Table 1 and Fig. 6 use a linear fit to the 23 whole-plateau means.
With the fitted 300 K reference and the [original rounding](../../README.md#compare-with-the-printed-tables),
the average linear expansion coefficient is **8.0430 × 10⁻⁶ K⁻¹**.

## Read or repeat this run

- [Simulation log](temp_v1.log) gives the temperature and volume readings used in Fig. 5.
- [LAMMPS input](temp_code.inp) reads `Ti(C0.75,N0.25)_v1.data` and sets the potential and initial velocities.
- [Heating schedule](temperature_curve.inp) defines the 50 ps ramps and plateaus in Fig. 1b.
- [Startup log](log.lammps) records the LAMMPS version and the switch to `temp_v1.log`.

For a new calculation, prepare the structure and both potential files in
a separate folder with the two inputs. Follow the [run guide](../../docs/REPRODUCIBILITY.md#use-the-lammps-inputs-as-a-simulation-template).

[Compare the five compositions](../README.md) · [Repository guide](../../README.md)
