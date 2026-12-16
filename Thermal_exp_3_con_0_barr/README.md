# LAMMPS simulation archive

I store the input scripts and saved trajectories' thermodynamic measurements for five TiCₓN₁₋ₓ compositions here. Each subfolder contains one `v1` run. I use these logs to calculate lattice expansion from 300 to 2500 K.

[Return to the repository guide](../README.md).

## Select a composition

I started with a TiC crystal and randomly replaced carbon atoms with nitrogen to reach each composition. The fraction of carbon among the carbon and nitrogen atoms is `x`. For example, at `x = 0.75`, carbon occupies three quarters of those sites.

[Section 2.2.2 of the paper](https://doi.org/10.1016/j.rineng.2025.107935) describes five runs with different atomic arrangements for each mixed composition. Here I analyze one archived `v1` run per composition. The [error bars](../docs/FIGURES.md#how-i-interpret-the-error-bars) describe fluctuations within that run. Comparing different arrangements would require measurements from the other runs.

| Folder guide | Composition | Carbon fraction x |
| --- | --- | ---: |
| [A: TiC](<A-Ti(C1.0,N0.0)/README.md>) | TiC | 1.00 |
| [B: TiC₀.₇₅N₀.₂₅](<B-Ti(C0.75,N0.25)/README.md>) | TiC₀.₇₅N₀.₂₅ | 0.75 |
| [C: TiC₀.₅N₀.₅](<C-Ti(C0.5,N0.5)/README.md>) | TiC₀.₅N₀.₅ | 0.50 |
| [D: TiC₀.₂₅N₀.₇₅](<D-Ti(C0.25,N0.75)/README.md>) | TiC₀.₂₅N₀.₇₅ | 0.25 |
| [E: TiN](<E-Ti(C0.0,N1.0)/README.md>) | TiN | 0.00 |

## Read the files

| File in each composition folder | How I use it |
| --- | --- |
| `temp_code.inp` | Set units, atom types, structure and potential filenames, time step, measurements, and initial conditions |
| `temperature_curve.inp` | Define the initial settling stages and repeated heating ramps and plateaus |
| `temp_v1.log` | Read the full run's thermodynamic measurements and LAMMPS output |
| `log.lammps` | Identify the LAMMPS version and startup commands |

I use the `metal` unit system. In each measurement table, `Step` is the time-step number, `PotEng` and `KinEng` are energies in eV, `Temp` is temperature in K, `Volume` is box volume in Å³, and `Press` is pressure in bar.

I model 4096 atoms in a periodic box containing 8 × 8 × 8 conventional cells. Each heating ramp and plateau lasts 50 ps. The logs record the full sequence to 4300 K; the analysis selects the 300–2500 K plateaus used for this study.

## Analyze the archive

From the repository root, I run:

```bash
python thermal_data_analysis.py
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

The first command analyzes the final 15 ps of each plateau. The second follows the whole-plateau, fitted-reference calculation with the original rounding convention. Both write their results to separate output files and leave these simulation records intact.

For the equations and exact settings, I use the [methods guide](../docs/REPRODUCIBILITY.md). For a new LAMMPS calculation, I follow its [simulation-template instructions](../docs/REPRODUCIBILITY.md#use-the-lammps-inputs-as-a-simulation-template), preparing the structure and potential files named by the inputs in a separate run directory.
