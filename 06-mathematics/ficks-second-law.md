---
id: MAT-0005
type: mathematics
name: Fick's second law
date: 1855
fields: [mathematics, chemistry, physics, engineering]
status: developing
---

# Fick’s second law

## What it lets you predict

The [first law](ficks-first-law.md) describes local diffusive flux. Combine it with conservation of the solute, assuming one spatial dimension, constant diffusivity and no bulk flow, reactions or material sources, to get `∂C/∂t = D ∂²C/∂x²`. The left side is the rate of concentration change in time and the right side describes curvature of the concentration profile scaled by diffusivity. A solution requires initial and boundary conditions. If diffusivity varies, the more general flux-divergence equation is required.

## Learn first

- Required for the scaling exercise: powers, ratios and unit conversions.
- Required for deriving the equation: [calculus](calculus.md), partial derivatives, [Fick's first law](ficks-first-law.md) and conservation of material.
- Recommended: sketch a concentration-versus-position graph and consider how its shape changes.

## Historical context

Adolf Fick's 1855 paper formalized liquid diffusion using an analogy with heat conduction. Modern conservation-law notation connects the flux equation to temporal evolution. See the [diffusion story](../03-discoveries-and-theories/diffusion.md#the-story-from-a-spreading-dye-to-a-mathematical-law).

## Worked example: diffusion time

For ordinary one-dimensional diffusion from a localized starting point in an unbounded, homogeneous medium, the characteristic spreading distance grows in proportion to the square root of time. The mean squared displacement is `2Dt`. With a fixed diffusivity, increasing a characteristic distance from 1 mm to 2 mm increases the corresponding characteristic time by a factor of four. This compares idealized scaling, not an exact time for every particle to arrive.

Contrast this with the first-law example: doubling thickness while holding boundary concentrations fixed halves steady flux in a linear-profile model. The two questions have different model assumptions.

## Connections

- [Diffusion](../03-discoveries-and-theories/diffusion.md): the physical phenomenon.
- [Fick's first law](ficks-first-law.md): the flux equation.
- [Calculus](calculus.md): derivatives in space and time.
- [Connection tree](../07-connections/concept-trees/calculus-and-diffusion.md): typed evidence and applications.

## Sources

- [Fick, On liquid diffusion (1855)](https://doi.org/10.1080/14786445508641925).
- [MIT OpenCourseWare, Cellular Biophysics, chapter 3](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/dcf09f6e9e48390c841f7603c6fbd774_manual4.pdf).
- [MIT OpenCourseWare, microscopic and macroscopic diffusion](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/558023884c98ea9c7ec141d2f7d2946b_rwalk.pdf).
