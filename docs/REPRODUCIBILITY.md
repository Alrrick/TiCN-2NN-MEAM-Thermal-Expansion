# Reproducing the thermal expansion analysis

Both [commands](../README.md#quick-start) read the same five LAMMPS logs.
The averaging window determines which measurements enter the fit. The
300 K reference sets the length used to convert the slope into a fractional
change per kelvin.

## Choose the calculation

| Choice | Paper figures: `generate_paper_figures.py` | Sample analysis: `thermal_data_analysis.py` |
| --- | --- | --- |
| Averaging window | Whole constant-temperature stage | Final 15 ps by default |
| Reference lattice value at 300 K | Fitted line at full precision by default | Measured average from the 300 K stage |
| Experimental values | TiC and TiN lattice measurements | Simulation data only |
| Main outputs | Figures, tables, and a calculation report | Sample, summary, and fit tables |

The figure command also fits each MD coefficient against carbon fraction.
The sample command fits each composition separately.

## Follow the sample calculation

The default `python thermal_data_analysis.py` command takes six steps.

1. Read complete measurement tables from each log.
2. Select constant-temperature stages from 300 to 2500 K, excluding the initial settling stage and heating ramps.
3. Calculate `a = V**(1/3) / 8` for each sample in the cubic box with eight cells per edge.
4. Select the final 15 ps of each plateau, including both endpoints.
5. Calculate the mean and sample standard deviation of temperature and lattice parameter.
6. Fit a straight line and a quadratic curve using the measured mean temperatures.

The full plateaus supply 57,730 rows in `samples.csv`. The averaging window
selects 151 samples per plateau, giving 115 rows in `plateau_summary.csv`
and 10 rows in `fits.csv`. The sample and summary tables use Å. The code
divides lengths by 10 before fitting in nm.

### Read the fit equations

Here `T` is temperature in K and `a` is the lattice parameter in nm.

```text
Straight line:    a(T) = a0 + a1*T
Quadratic curve:  a(T) = a0 + a1*T + a2*T²
```

The fitted numbers `a0`, `a1`, and `a2` describe the line or curve. Each temperature point has equal weight. The output also includes R², a score that describes how closely the fit follows the data. A score near 1 means a close fit, but does not by itself prove that the physical model is correct.

For a straight line, the average expansion coefficient is the slope divided by the reference length.

```text
alpha_average = a1 / a300
```

Here, `a300` is the reference lattice value at 300 K. The table above explains how each command selects it.

For a quadratic curve, the expansion coefficient varies with temperature.

```text
alpha(T) = (a1 + 2*a2*T) / a(T)
```

The average coefficient column stays empty for quadratic fits.

### Read the spread and error values

In the sample-analysis tables, names ending in `_std` describe the spread of the samples. The sample standard deviation uses `ddof=1`. This spread is not the same as the uncertainty in the average.

Measurements close together in time can be related. Time correlation can reduce the effective number of independent readings. The [figure guide](FIGURES.md) explains the notebook's original error-bar calculation and its limits.

## Compare the two sets of results

Both columns give slopes in 10⁻⁶ nm/K. The paper column uses whole plateaus.

| Composition | Final 15 ps | Paper Table 1 |
| --- | ---: | ---: |
| TiC | 3.01042 | 3.0116 |
| TiC₀.₇₅N₀.₂₅ | 3.46117 | 3.4625 |
| TiC₀.₅N₀.₅ | 3.64862 | 3.6487 |
| TiC₀.₂₅N₀.₇₅ | 3.73919 | 3.7399 |
| TiN | 3.77365 | 3.7719 |

The command `python generate_paper_figures.py --legacy-rounding` reproduces the paper's five linear slopes and average expansion coefficients at the printed precision. See the [figure guide](FIGURES.md).

The reference choice matters too. For TiC, the measured mean is near 0.432615 nm at the 300 K stage. Legacy mode uses the line's fitted and rounded value, 0.4321 nm, as shown in Table 1. The default now retains the full fitted value. This intentionally changes the last digits of alpha and the subsequent composition fits.

## Track each analysis run

Both commands write `manifest.json` containing the actual settings, SHA-256 input
and library-source hashes, Python/package versions, and Git revision/dirty state
when available. A null Git revision means metadata was unavailable; source
hashes still identify the implementation. The manifest is written after a
successful run. Use a fresh output directory for each analysis policy.

The fitting engine centers and scales temperature before least squares and
transforms coefficients and covariance back to K-based units. Coefficients
remain full precision in `fits.csv`. Legacy mode rounds the fitted reference
and the figure coefficient tables before composition fits, matching the old
notebook. Covariance calculations always use the unrounded model.

`fit_uncertainties.csv` contains uncertainty in the fitted mean at 300 K and,
for linear fits, propagated uncertainty in slope/fitted_a(300), including
covariance. These estimates describe uncertainty in the regression. Variation across
independent MD runs requires separate analysis. A prediction standard error here excludes the additional
scatter of a new observation.

## Check the saved simulation settings

The analysis uses one saved trajectory, labeled `v1`, for each of the five compositions. The logs contain the temperature, energy, volume, and pressure needed to follow the heating process and calculate lattice expansion.

The saved logs identify LAMMPS **23 Jun 2022, Update 1**. The table lists the settings for a repeat simulation.

| Setting | Archived value |
| --- | --- |
| Crystal | B1 structure: 4096 atoms in 8 × 8 × 8 unit cells |
| Boundaries | Periodic in all three directions: the box repeats beyond each edge |
| LAMMPS units | `metal`: eV, Å, ps, K, and bar |
| Atom types | 1 = Ti, 2 = C, 3 = N; `atom_style charge` |
| Interaction model | `pair_style meam/c`, using `library.meam` and `TiCN.meam` |
| Time step | 0.001 ps, or 1 femtosecond |
| Temperature control | NPT, with a temperature damping time of 0.1 ps |
| Pressure control | Equal pressure in all directions, target 0 bar, damping time 1 ps |
| Initial drag | 0.2 in the archived LAMMPS inputs and logs |
| Each ramp or plateau | 50,000 steps, or 50 ps |
| Temperature increase | 100 K per ramp |
| Measurement interval | 100 steps, or 0.1 ps |
| Momentum correction | Every 10 steps: remove overall motion and rotation, then rescale to preserve kinetic energy |
| Starting velocity seed | 733438 |
| Initial energy minimization | Conjugate gradient; tolerances 1e-5 and 1e-7; limits of 1000 iterations and evaluations |

The NPT ensemble keeps the number of atoms fixed and controls pressure and
temperature. The thermostat and barostat exchange energy with the system,
so the total energy of the atoms can fluctuate.

Each full log contains 83 measurement blocks. Energy minimization and an
initial settling stage with drag precede the 300 K plateau. Forty heating
ramps and plateaus extend to 4300 K. The analysis uses only 300–2500 K.
The presence of later readings alone does not establish crystal stability.

The reader selects block indices 2, 4, …, 46, counting from zero.
The columns `Step PotEng KinEng Temp Volume Press` give step number,
potential energy, kinetic energy, temperature, volume and pressure.

## Use the LAMMPS inputs as a simulation template

Each run uses two input files. `temp_code.inp` sets the structure, atom types, potential, time step, and outputs. `temperature_curve.inp` sets the initial settling stage and the sequence of heating ramps and plateaus.

For a new simulation, prepare a working directory containing both input scripts, the structure file named by `read_data`, and the potential files `library.meam` and `TiCN.meam`. Use a compatible LAMMPS executable supporting the specified `meam/c` style. Run the command in the prepared directory.

```bash
lmp -in temp_code.inp
```

Give each new run its own directory and record its starting structure, random seed, potential source, and LAMMPS version. The archived input uses `variable i loop 40`, which extends the heating sequence to 4300 K. In a new input, `variable i loop 22` ends the sequence at 2500 K, the upper temperature used for this analysis.

The [LAMMPS background guide](MD_BACKGROUND.md) explains the physical purpose of these settings. The [other-materials guide](OTHER_MATERIALS.md) shows how to adapt the workflow to another cubic system.
