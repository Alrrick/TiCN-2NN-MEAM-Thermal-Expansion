# Adapting the analysis to another material

Start with the [TiCN example](../README.md#quick-start) to check the Python
environment and the expected outputs. The log reader assumes a cubic box
and a specific heating schedule. The sample command accepts new composition
labels. The paper figures use the five TiCN compositions.

## Choose an interaction model

An interatomic potential describes the energy and forces between atoms.
The TiCN simulations use the second-nearest-neighbor modified embedded-atom
method (2NN MEAM). For a new material, choose a potential tested for its
elements, crystal structure and temperature range. Compare predicted
lattice parameters and crystal stability with reliable measurements.

## Prepare the crystal

Save the atom positions, atom types, masses and box dimensions. For mixed
materials, record how the atoms populate the sites and which random seeds
control their placement. Testing several arrangements and box sizes can
reveal whether the results depend on the starting configuration.

For a cubic box, the lattice parameter equals the cube root of the volume
divided by the number of conventional cells along one edge. Set that count
with `--cells-per-axis`. The TiCN simulations use eight. For a crystal
that expands differently along different axes, record each length and
adapt the reader to analyze the directions separately.

## Check the heating schedule

Test the sensitivity to the time step, heating rate, pressure controls and
settling time. Monitor the atom count, energy, temperature, pressure and
volume throughout heating. Choose an averaging window after checking when
the readings settle. The 15 ps default applies to the TiCN example.

The reader expects energy minimization, a settling stage with drag, a 300 K
plateau and alternating heating ramps and plateaus in 100 K increments.
A different schedule or set of log columns requires changes to the
[reader](../ticn_analysis/io.py).

## Analyze the saved runs

The reader uses each folder name as a label. Place one log per folder.

```text
material_runs/
  composition_A/temp_v1.log
  composition_B/temp_v1.log
```

This example uses ten cells per edge, a 0.001 ps time step and the final
15 ps of each plateau through 1500 K. Replace the log path with the folder
containing the runs. The upper temperature must fall on a 100 K increment
above 300 K.

```bash
python thermal_data_analysis.py \
  --log-root /path/to/material_runs \
  --cells-per-axis 10 \
  --timestep-ps 0.001 \
  --window-ps 15 \
  --max-temperature 1500 \
  --output-dir results/other_material
```

## Evaluate the fits

Compare the fitted values with the plateau means. Restrict each fit to
a single phase, since a change in structure or melting can alter the
expansion behavior. Assess fluctuations within each run separately from
differences between independent runs.

Report the starting structures, potential source, software version, seeds,
simulation settings and analysis commands alongside the [outputs](OUTPUTS.md).
