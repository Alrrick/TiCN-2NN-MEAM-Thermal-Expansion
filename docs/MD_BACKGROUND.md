# The physics behind my LAMMPS simulations

I study how the carbon-to-nitrogen ratio changes the thermal expansion of titanium carbonitride, TiCₓN₁₋ₓ. My aim is to connect atomic motion with a quantity useful at the scale of a coating: how much the material expands when its temperature rises.

This guide explains the molecular-dynamics part of our [thermal-expansion paper](https://doi.org/10.1016/j.rineng.2025.107935). I use the experimental lattice values reported there as comparison data; the XRD analysis was performed by other contributors.

## Why composition matters

TiC and TiN share the B1, or rock-salt, crystal structure. Carbon and nitrogen occupy the same kind of sites, allowing me to study a continuous composition range. I simulate five carbon fractions: 1, 0.75, 0.5, 0.25, and 0.

When a coating and its substrate expand by different amounts, heating creates internal stress. By calculating expansion across the TiCN composition range, I connect the atomic model to the choice of coating composition.

## How I model the atoms

I use molecular dynamics to calculate atomic motion in small time steps. At each step, LAMMPS evaluates the forces and updates the atom positions and velocities.

The forces come from a **2NN MEAM potential**, short for second-nearest-neighbor modified embedded-atom method. I account for both the distances between atoms and the arrangement of their neighbors. In the B1 structure, each titanium atom has six nearest neighbors on carbon or nitrogen sites. Its next shell contains twelve titanium atoms. The second shell helps describe how the crystal responds as the distances between atoms change. I use the Ti–C–N model described in our [potential paper](https://doi.org/10.1016/j.commatsci.2023.112615).

My simulation box contains 4096 atoms arranged in 8 × 8 × 8 conventional unit cells. Each cell contains four titanium atoms and four carbon or nitrogen atoms, giving 512 × 8 = 4096 atoms. I use periodic boundaries in all three directions: atoms leaving one side of the box re-enter through the opposite side. This represents the interior of a bulk crystal.

## How I heat the crystal

I use a time step of 1 femtosecond, or 0.001 ps. I control temperature and pressure with the NPT method. Here, N means a fixed number of atoms, P means controlled pressure, and T means controlled temperature.

The pressure control allows the box to change size as the crystal heats. That change in volume is the basis of my expansion measurement. The archived inputs set the target pressure to 0 bar and apply the same pressure control in all directions.

I begin at 300 K. After initial settling, I alternate a 50 ps heating ramp with a 50 ps constant-temperature plateau. Each ramp raises the target temperature by 100 K. I analyze the plateaus from 300 to 2500 K.

A plateau separates the heating step from the measurement stage. It lets me average the crystal's fluctuations around a fixed target temperature. I record thermodynamic quantities every 100 time steps, which corresponds to 0.1 ps.

## How volume becomes a lattice parameter

For my cubic box, the side length is the cube root of its volume. Dividing that length by eight gives the lattice parameter of one conventional unit cell:

```text
a = V^(1/3) / 8
```

I calculate this value for each recorded sample and then average over the chosen part of the plateau. The sample-analysis command uses the last 15 ps by default. The publication-table command uses the whole plateau. I record these choices with every result.

LAMMPS reports length in Å for the `metal` unit system. I divide by 10 when expressing the lattice parameter in nm.

## How I calculate thermal expansion

I first fit a straight line:

```text
a(T) = a0 + a1*T
```

The slope `a1` tells me how quickly the lattice parameter increases with temperature. I divide that slope by a reference lattice parameter at 300 K to obtain the average linear expansion coefficient:

```text
alpha_average = a1 / a300
```

The word *linear* here refers to expansion in length. For small isotropic changes in a cubic material, the fractional volume change is approximately three times the fractional length change.

I also fit a quadratic curve:

```text
a(T) = a0 + a1*T + a2*T²
alpha(T) = (a1 + 2*a2*T) / a(T)
```

The quadratic term lets me study curvature in the temperature dependence. I assess the fit to the lattice parameter and the behavior of its coefficients separately: a close fit to the overall expansion does not by itself establish an accurate second-order coefficient.

## What I learn from the composition series

In the published linear MD results, the average expansion coefficient increases from about 6.97 × 10⁻⁶ K⁻¹ for TiC to 8.89 × 10⁻⁶ K⁻¹ for TiN. The nitrogen-rich compositions therefore show a larger fractional length change per degree in this analysis.

For a sense of scale, a constant coefficient of 8 × 10⁻⁶ K⁻¹ over a 100 K increase gives a fractional length change of about 0.0008, or 0.08%. This is an illustration of the coefficient's meaning; the actual fitted values depend on composition and analysis choice.

I use Figure 5 to inspect lattice expansion with temperature, Figure 6 to compare linear coefficients across compositions, and Figure 7 to examine the quadratic coefficients. The published-value option is:

```bash
python generate_paper_figures.py --legacy-rounding --output-dir results/paper_legacy
```

My [figure guide](FIGURES.md) explains the output tables. My [methods guide](REPRODUCIBILITY.md) records the units, settings, and formulas, and my [adaptation guide](OTHER_MATERIALS.md) shows how I apply the same reasoning to another cubic material.
