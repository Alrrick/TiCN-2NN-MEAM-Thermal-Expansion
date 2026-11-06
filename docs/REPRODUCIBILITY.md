# How I check and repeat the analysis

I use this guide to explain my calculation choices and the files still needed to repeat the full study. For the shortest path to running the code, start with my [main guide](../README.md).

## Choose the calculation you want to repeat

I provide two commands. They share the same simulation logs but use different averaging and reference choices.

| Choice | Paper figures: `generate_paper_figures.py` | Sample analysis: `thermal_data_analysis.py` |
| --- | --- | --- |
| Samples I average | Whole constant-temperature stage | Final 15 ps by default |
| Reference lattice value at 300 K | Value from the fitted line; full precision by default | Measured average from the 300 K stage |
| Experimental values | I include TiC and TiN lattice measurements | I use simulation data only |
| Main outputs | Figures, tables, and a calculation report | Sample, summary, and fit tables |

In my paper, I describe using the last 15 ps of each stage. My original notebook uses the whole stage. I keep both approaches available and document the difference instead of treating their outputs as interchangeable.

The figure command also fits the results across the five compositions. The sample-analysis command fits each composition separately.

## Follow the sample-analysis calculation

When I run `python thermal_data_analysis.py`, I follow these steps:

1. I read the complete measurement tables from each log.
2. I select the constant-temperature stages from 300 to 2500 K. I leave out the initial settling stage and the heating ramps.
3. I calculate each lattice parameter from the box volume: `a = V**(1/3) / 8`. This assumes my cubic box has eight unit cells along each side.
4. I keep the last 15 ps of each selected stage, including both ends of that time interval.
5. I calculate the average temperature, average lattice parameter, and spread of the samples.
6. I fit a straight line and a quadratic curve to the averages. I use the measured average temperatures, not just the target temperatures.

I expect 57,730 rows in `samples.csv`, 115 rows in `plateau_summary.csv`, and 10 rows in `fits.csv`. Each default 15 ps window contains 151 samples. The samples file keeps the whole plateau; I apply the window only when making the summaries.

I save lattice parameters in Å in the sample and summary tables. I divide by 10 to get nm before fitting.

### Read the fit equations

I use these equations, where `T` is temperature and `a` is the lattice parameter:

```text
Straight line:    a(T) = a0 + a1*T
Quadratic curve:  a(T) = a0 + a1*T + a2*T²
```

The fitted numbers `a0`, `a1`, and `a2` describe the line or curve. I give each temperature point equal weight when fitting. The output also includes R², a score that describes how closely the fit follows the data. A score near 1 means a close fit, but does not by itself prove that the physical model is correct.

For the straight line, I calculate the average expansion coefficient as:

```text
alpha_average = a1 / a300
```

Here, `a300` is the reference lattice value at 300 K. The table above explains how I choose it in each command.

For a quadratic curve, I can calculate expansion at a particular temperature with:

```text
alpha(T) = (a1 + 2*a2*T) / a(T)
```

I do not export a single average expansion coefficient for the quadratic fit.

### Read the spread and error values

In the sample-analysis tables, names ending in `_std` describe the spread of the samples. I calculate the sample standard deviation using `ddof=1`. This spread is not the same as the uncertainty in the average.

Measurements close together in time can be related. I would need to study that relationship, and compare separate runs, before treating every sample as independent. My [figure guide](FIGURES.md) explains the notebook's original error-bar calculation and its limits.

## Compare the two sets of results

I get the following slopes from the final-15-ps analysis. I show the paper values beside them, in units of 10⁻⁶ nm/K:

| Composition | Final 15 ps | Paper Table 1 |
| --- | ---: | ---: |
| TiC | 3.01042 | 3.0116 |
| TiC₀.₇₅N₀.₂₅ | 3.46117 | 3.4625 |
| TiC₀.₅N₀.₅ | 3.64862 | 3.6487 |
| TiC₀.₂₅N₀.₇₅ | 3.73919 | 3.7399 |
| TiN | 3.77365 | 3.7719 |

With `generate_paper_figures.py --legacy-rounding`, I reproduce the paper's five linear slopes and average expansion coefficients at the printed precision. I list those values in the [figure guide](FIGURES.md).

The reference choice matters too. For TiC, I measure a mean near 0.432615 nm at the 300 K stage. Legacy mode uses the line's fitted and rounded value, 0.4321 nm, as shown in Table 1. The default now retains the full fitted value. This intentionally changes the last digits of alpha and the subsequent composition fits.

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
covariance. These are conditional regression estimates, not uncertainty from
independent MD runs. A prediction standard error here excludes the additional
scatter of a new observation.

## Check the saved simulation settings

I have one saved run, labeled `v1`, for each composition. My paper describes five different carbon/nitrogen arrangements for each mixed composition. I still need to add those extra runs. I also need the raw X-ray measurements; the notebook contains only the processed lattice values.

The saved logs identify LAMMPS **23 Jun 2022, Update 1**. I summarize their settings here for readers who want to repeat the simulations:

| Setting | Value in my saved files |
| --- | --- |
| Crystal | B1 structure: 4096 atoms in 8 × 8 × 8 unit cells |
| Boundaries | Periodic in all three directions: the box repeats beyond each edge |
| LAMMPS units | `metal`: eV, Å, ps, K, and bar |
| Atom types | 1 = Ti, 2 = C, 3 = N; `atom_style charge` |
| Interaction model | `pair_style meam/c`, using `library.meam` and `TiCN.meam` |
| Time step | 0.001 ps, or 1 femtosecond |
| Temperature control | NPT, with a temperature damping time of 0.1 ps |
| Pressure control | Equal pressure in all directions, target 0 bar, damping time 1 ps |
| Initial drag | 0.2 in the files; I report 0.1 in the paper and still need to resolve this difference |
| Each ramp or plateau | 50,000 steps, or 50 ps |
| Temperature increase | 100 K per ramp |
| Measurement interval | 100 steps, or 0.1 ps |
| Momentum correction | Every 10 steps: remove overall motion and rotation, then rescale to preserve kinetic energy |
| Starting velocity seed | 733438 |
| Initial energy minimization | Conjugate gradient; tolerances 1e-5 and 1e-7; limits of 1000 iterations and evaluations |

NPT means I control the number of atoms, pressure, and temperature. The temperature and pressure controls can exchange energy with the atomic system. I therefore do not expect its physical total energy to stay fixed, as it would in an ideal constant-energy simulation.

Each full log has 83 measurement blocks. I begin with energy minimization, then an initial settling stage with drag, then a 300 K plateau. I follow these with 40 heating ramps and plateaus, reaching 4300 K. My analysis selects only 300–2500 K. I do not assume the crystal remains stable at the higher temperatures just because the log contains data there.

For readers checking the code, I select block indices 2, 4, …, 46, counting from zero. The expected columns are `Step PotEng KinEng Temp Volume Press`: step number, potential energy, kinetic energy, temperature, volume, and pressure.

## Run a new simulation only after restoring the missing files

I cannot rerun the simulations from this folder alone yet. Each composition folder needs its original `Ti(C...,N...)_v1.data` structure file, plus `library.meam` and `TiCN.meam`. I cannot recover the exact starting atom positions from the saved volume and temperature measurements.

Once I restore those files, I can run a compatible LAMMPS build that supports `meam/c`. I would run a copy of the folder to preserve the original logs:

```bash
# First restore the missing structure and potential files.
# Replace lmp below if your compatible LAMMPS executable has another name.
mkdir -p results/reruns
cp -r 'Thermal_exp_3_con_0_barr/A-Ti(C1.0,N0.0)' results/reruns/TiC
cd results/reruns/TiC
lmp -in temp_code.inp
```

I have not tested this new simulation run during repository preparation. The saved instructions heat to 4300 K. To stop a copied input at 2500 K, I would change `variable i loop 40` to `variable i loop 22` in its `temperature_curve.inp` and record the change.

If I move to another LAMMPS version, I would check any required command changes against the original version. I would also record the source and sharing terms of the potential files.

## Before I publish

I still need to add the missing structures, potential files, extra runs, and X-ray data and analysis. I also need to choose a software/data license and resolve the drag setting noted above.

I exclude my local paper copy with `.gitignore`. Before publishing, I need to check whether Git already tracks it or has an older copy in its history:

```bash
git check-ignore -v Paper_2.pdf
git ls-files -- Paper_2.pdf
git log --all -- Paper_2.pdf
```

I expect the first command to show the ignore rule and the second to print nothing. If Git already tracks the PDF, I can stop tracking it while keeping my local copy with:

```bash
git rm --cached -- Paper_2.pdf
```

That command does not erase an older committed copy. I still need to check the history before release. I could not verify that history in the preparation environment because Git was unavailable and the exposed `.git` folder was empty and read-only.
