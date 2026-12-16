# Lattice expansion from 300 to 2500 K

Figure 5 shows how the lattice parameter changed with temperature in these
LAMMPS runs. TiC had the largest cell at 300 K, but TiN showed
the greatest increase in cell size during heating.

## Compare the five compositions

The starting structures came from TiC crystals in which nitrogen replaced
randomly selected carbon atoms.
At `x = 0.75`, for example, carbon occupies three quarters of those sites.
The table gives the mean lattice parameter `a` over the final 15 ps of
each endpoint plateau. The temperatures are the LAMMPS targets.

| Case | x | LAMMPS | a at 300 K (Å) | a at 2500 K (Å) |
| --- | ---: | --- | ---: | ---: |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 4.32615 | 4.39210 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 4.30764 | 4.38472 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 4.28946 | 4.37019 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 4.27041 | 4.35300 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 4.24402 | 4.32822 |

[Section 2.2.2 of the paper](https://doi.org/10.1016/j.rineng.2025.107935) describes five runs with different atomic arrangements for each mixed composition. The analysis here uses one archived `v1` run per composition. The [error bars](../docs/FIGURES.md#how-to-interpret-the-error-bars) describe fluctuations within that run. Comparing different arrangements would require measurements from the other runs.

## Read the files

| File in each composition folder | Purpose |
| --- | --- |
| `temp_code.inp` | Set units, atom types, structure and potential filenames, time step, measurements, and initial conditions |
| `temperature_curve.inp` | Define the initial settling stages and repeated heating ramps and plateaus |
| `temp_v1.log` | Read the full run's thermodynamic measurements and LAMMPS output |
| `log.lammps` | Identify the LAMMPS version and startup commands |

LAMMPS uses the `metal` unit system. In each measurement table, `Step` is the time-step number, `PotEng` and `KinEng` are energies in eV, `Temp` is temperature in K, `Volume` is box volume in Å³, and `Press` is pressure in bar.

Each run models 4,096 atoms in a periodic box containing 8 × 8 × 8 conventional cells. Each heating ramp and plateau lasts 50 ps. The logs record the full sequence to 4300 K. The analysis selects the 300–2500 K plateaus used for this study.

## Analyze the archive

After [setting up Python](../README.md#quick-start), run both commands from the repository root.

```bash
python thermal_data_analysis.py
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

The first command analyzes the final 15 ps of each plateau. The second follows the whole-plateau, fitted-reference calculation with the original rounding convention. Both write their results to separate output files and leave these simulation records intact.

For the equations and exact settings, see the [methods guide](../docs/REPRODUCIBILITY.md). For a new LAMMPS calculation, follow the [simulation-template instructions](../docs/REPRODUCIBILITY.md#use-the-lammps-inputs-as-a-simulation-template) and prepare the structure and potential files in a separate run directory.

[Repository guide](../README.md)
