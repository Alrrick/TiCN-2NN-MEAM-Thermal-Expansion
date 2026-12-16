# How a crystal’s volume reveals thermal expansion

Titanium carbide (TiC) and titanium nitride (TiN) share the B1 crystal
structure, the arrangement of atoms in rock salt. Carbon and nitrogen
can occupy the same kind of site. In TiCₓN₁₋ₓ, the carbon fraction `x`
ranges from 0 for TiN to 1 for TiC.

The [study](https://doi.org/10.1016/j.rineng.2025.107935) compared five
compositions to find how this substitution affects expansion. The result
matters for coatings because a difference in expansion between a coating
and its substrate can create stress during heating.

## How the atoms interact

Molecular dynamics follows the motion of atoms in short time steps.
At each step, LAMMPS calculates forces and updates positions and velocities.
The [Ti–C–N potential](https://doi.org/10.1016/j.commatsci.2023.112615)
uses the second-nearest-neighbor modified embedded-atom method (2NN MEAM).
An atom’s energy depends on the distances and arrangement of nearby atoms.
In a B1 crystal, each titanium atom has six carbon or nitrogen neighbors
in the nearest shell and twelve titanium neighbors in the next shell.

Each conventional cubic cell contains four titanium atoms and four carbon
or nitrogen atoms. A box of 8 × 8 × 8 cells therefore contains 4,096 atoms.
Periodic boundaries represent the interior of a bulk crystal. An atom that
leaves one side of the box reappears on the opposite side.

## How the crystal heats up

The simulation uses a time step of one femtosecond (0.001 ps).
In the NPT ensemble, the number of atoms stays fixed while a thermostat
controls temperature and a barostat controls pressure. The barostat lets
the box change size to maintain a target pressure of 0 bar. All three
edges change by the same fraction.

After the crystal settles at 300 K, each 50 ps heating ramp raises the
target temperature by 100 K. A 50 ps stage at the new target follows.
During this stage, called a plateau, the measured temperature and volume
fluctuate. LAMMPS records both every 100 steps (0.1 ps). The analysis uses
the 23 plateaus from 300 to 2500 K.

## How volume becomes a lattice parameter

The cube root of the box volume gives the length of one edge. Eight cells
span that edge, so the lattice parameter of one cell is

```text
a = V^(1/3) / 8
```

With LAMMPS `metal` units, volume is in Å³ and length is in Å. Dividing
by 10 converts Å to nm. The analysis calculates a length for every sample
before averaging over the last 15 ps (sample command) or the full plateau
(figure command).

## How the fits describe expansion

A straight line describes the average change in lattice parameter with
temperature. Its slope `a1` has units of nm/K. Dividing by the reference
length at 300 K gives the average linear expansion coefficient in K⁻¹.

```text
a(T) = a0 + a1*T
alpha_average = a1 / a300
```

Here *linear expansion* refers to length. For small changes in a crystal
that expands equally in all directions, the fractional change in volume
is about three times the fractional change in length.

A quadratic fit allows the slope to change with temperature. At any
temperature in the fitted range, the local slope divided by the fitted
length gives the temperature-dependent expansion coefficient.

```text
a(T) = a0 + a1*T + a2*T²
alpha(T) = (a1 + 2*a2*T) / a(T)
```

## What changes with composition

The simulated average coefficient increased from 6.97 × 10⁻⁶ K⁻¹ for
TiC to 8.89 × 10⁻⁶ K⁻¹ for TiN. For scale, a constant coefficient of
8 × 10⁻⁶ K⁻¹ over 100 K corresponds to a length increase of 0.08%.

Figure 5 shows how the lattice parameter changes with temperature.
Figures 6 and 7 compare the linear and quadratic fits across compositions.
A close fit to the overall lattice parameter can coexist with substantial
uncertainty in the small contribution from curvature.

[Figures and tables](FIGURES.md) · [Methods](REPRODUCIBILITY.md) · [Other materials](OTHER_MATERIALS.md)
