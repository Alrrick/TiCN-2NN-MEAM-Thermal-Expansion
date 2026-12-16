# Lattice expansion from 300 to 2500 K

Here I share the LAMMPS inputs and logs behind Fig. 5 of
[our paper](https://doi.org/10.1016/j.rineng.2025.107935). You can use
them to follow how the lattice parameter changed as I heated each crystal.
TiC had the largest unit cell at 300 K. TiN showed the greatest increase
in cell size between 300 and 2500 K.

## Compare the five compositions

I started with TiC and replaced randomly selected carbon atoms with
nitrogen. For case B, for example, I replaced one carbon atom in four.
The remaining carbon fraction was `x = 0.75`.

To compare the two ends of the temperature range, I averaged the lattice
parameter `a` over the last 15 ps at each target temperature. Select a
case for the calculation or open its log to inspect the readings.

| Case | x | LAMMPS | a at 300 K (Å) | a at 2500 K (Å) |
| --- | ---: | --- | ---: | ---: |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 4.32615 | 4.39210 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 4.30764 | 4.38472 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 4.28946 | 4.37019 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 4.27041 | 4.35300 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 4.24402 | 4.32822 |

In [Section 2.2.2](https://doi.org/10.1016/j.rineng.2025.107935), we
describe five runs with different arrangements of carbon and nitrogen
for each mixed composition. Here I share one `v1` run per composition.
The [error bars](../docs/FIGURES.md#how-to-interpret-the-error-bars)
estimate the uncertainty in each mean within that run. Comparing the
different atomic arrangements would require the other runs as well.

## Read the files

| File in each composition folder | Purpose |
| --- | --- |
| `temp_code.inp` | Set units, atom types, structure and potential filenames, time step, measurements, and initial conditions |
| `temperature_curve.inp` | Define the initial settling stages and repeated heating ramps and plateaus |
| `temp_v1.log` | Read the full run's thermodynamic measurements and LAMMPS output |
| `log.lammps` | Identify the LAMMPS version and startup commands |

I used the LAMMPS `metal` units. In each table, `Step` counts time steps,
`PotEng` and `KinEng` give energies in eV, `Temp` gives temperature in K,
`Volume` gives box volume in Å³ and `Press` gives pressure in bar.

Each periodic box contains 4,096 atoms in 8 × 8 × 8 conventional cells.
I alternated 50 ps heating ramps with 50 ps plateaus. The logs extend
to 4300 K. For this study I analyzed the plateaus from 300 to 2500 K.

## Analyze the archive

After [setting up Python](../README.md#quick-start), run both commands from the repository root.

```bash
python thermal_data_analysis.py
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

The first command gives you the endpoint values above. The second uses
whole plateaus, a fitted reference at 300 K and the original rounding
to reproduce the MD coefficients in Table 1. The [methods guide](../docs/REPRODUCIBILITY.md)
explains how these choices affect the results.

To run a new simulation, prepare the starting structure and both potential
files in a separate directory and follow the [LAMMPS instructions](../docs/REPRODUCIBILITY.md#use-the-lammps-inputs-as-a-simulation-template).

[Repository guide](../README.md)
