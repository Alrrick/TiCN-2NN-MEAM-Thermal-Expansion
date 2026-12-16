# E · TiN from 300 to 2500 K

I used titanium nitride (TiN) as the nitrogen-rich end of the series
(`x = 0`). Of the five crystals I simulated, TiN had the smallest unit
cell at 300 K and the largest average expansion coefficient.

I heated a cubic B1 crystal of 4,096 atoms at a target pressure of 0 bar.
The simulation box contained 8 × 8 × 8 conventional cells. Averaging
the last 15 ps at each target temperature gave a lattice parameter of
**4.24402 Å** at 300 K and **4.32822 Å** at 2500 K.

You can check both values by running [the sample analysis](../../README.md#follow-the-averaging-method-in-section-222).
In `results/plateau_summary.csv`, find `E-Ti(C0.0,N1.0)`
and read `latt_mean` for blocks 300 and 2500.

For Table 1 and Fig. 6, I averaged each of the 23 plateaus in full and
fitted a line to those means. Using the fitted 300 K reference and the
[original rounding](../../README.md#compare-with-the-printed-tables), I obtained
an average linear expansion coefficient of **8.8855 × 10⁻⁶ K⁻¹**.

## Read or repeat this run

- [Simulation log](temp_v1.log) gives the temperature and volume readings used in Fig. 5.
- [LAMMPS input](temp_code.inp) reads `Ti(C0.0,N1.0)_v1.data` and sets the potential and initial velocities.
- [Heating schedule](temperature_curve.inp) defines the 50 ps ramps and plateaus in Fig. 1b.
- [Startup log](log.lammps) records the LAMMPS version and the switch to `temp_v1.log`.

For a new calculation, prepare the structure and both potential files in
a separate folder with the two inputs. Follow the [run guide](../../docs/REPRODUCIBILITY.md#use-the-lammps-inputs-as-a-simulation-template).

[Compare the five compositions](../README.md) · [Repository guide](../../README.md)
