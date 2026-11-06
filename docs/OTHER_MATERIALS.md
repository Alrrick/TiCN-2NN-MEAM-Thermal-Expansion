# How I would study another material

I would first run the TiCN example and check its outputs. Then I would change one part of the model at a time. My current reader expects a cubic crystal and a particular heating schedule. Other structures may need changes to the code.

## 1. Choose how the atoms interact

I use an **interatomic potential**: a model that calculates the energy and forces between atoms. For TiCN, I use the second-nearest-neighbor modified embedded-atom method, or **2NN MEAM**.

For another material, I would choose a potential tested for its elements, crystal structure, and temperature range. Changing element names in my files is not enough. I would compare basic properties, such as lattice size and stability, with reliable measurements.

## 2. Build and save the starting structure

I would save the atom positions, atom types, masses, and cell dimensions. For mixed materials, I would also save the rules and random seeds used to place the different atoms. A seed lets me repeat the same random choices.

I would test several arrangements and more than one system size. This helps me check whether a result depends too strongly on a particular starting structure or number of atoms.

## 3. Check how I measure expansion

For my cubic simulation box, I calculate the lattice parameter as:

```text
a = cube root of box volume / number of unit cells along one side
```

A **unit cell** is the repeating building block of the crystal. My TiCN box has eight cells along each side. I can change that number with `--cells-per-axis`.

For a crystal that expands differently in different directions, I would measure each direction separately. The cube-root formula would hide those differences. I would need to change both the simulation output and the Python reader.

## 4. Check the simulation settings

I would test the time step, heating rate, pressure controls, and time allowed for the material to settle. I would inspect energy, pressure, temperature, and volume during the run.

My saved inputs include `thermo_modify lost ignore`, which can hide lost atoms. For a new study, I would check for lost atoms explicitly rather than assume a completed run is valid.

## 5. Match the file layout

My reader searches for files named `temp_v1.log` inside each material subfolder. For example:

```text
material_runs/
  composition_A/temp_v1.log
  composition_B/temp_v1.log
```

I use each folder name as a label in the output tables. The reader expects this sequence:

1. An initial energy-minimization stage.
2. An initial settling stage with drag.
3. A constant-temperature stage at 300 K.
4. Alternating heating and constant-temperature stages, rising by 100 K each time.

For another schedule, different log columns, or extra runs, I would update the reader. Renaming files alone would not be enough.

## 6. Analyze suitable data

For another cubic system with the same file layout and schedule, I could use:

```bash
python thermal_data_analysis.py \
  --log-root /path/to/material_runs \
  --cells-per-axis 10 \
  --timestep-ps 0.001 \
  --window-ps 15 \
  --max-temperature 1500 \
  --output-dir results/other_material
```

Replace `/path/to/material_runs` with your actual folder. Here is how I read the settings:

| Setting | Meaning in this example |
| --- | --- |
| `--cells-per-axis 10` | Ten unit cells along each side of the cubic box |
| `--timestep-ps 0.001` | Each simulation step lasts 0.001 ps |
| `--window-ps 15` | Average the final 15 ps of each plateau |
| `--max-temperature 1500` | Include plateaus from 300 to 1500 K |
| `--output-dir` | Choose where to save the tables |

The maximum temperature must be 300 K plus a whole number of 100 K steps. I would choose the averaging window only after checking that the material had settled. My 15 ps choice is not a universal rule.

This command only analyzes saved logs. I would still need to build the structures and run the new simulations separately.

## 7. Check and share the results

I would inspect how closely the lines and curves follow the data. I would avoid extending a fitted curve across melting or a change in crystal structure. I would also distinguish normal fluctuations within one run from differences between separate runs.

When sharing a new study, I would include the starting structures, potential source, software version, random seeds, simulation settings, and analysis commands. These records let someone else check how I reached my results.
