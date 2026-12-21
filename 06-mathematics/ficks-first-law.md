---
id: MAT-0004
type: mathematics
name: Fick's first law
date: 1855
fields: [mathematics, chemistry, physics, engineering]
status: developing
---

# Fick’s first law

## What it lets you predict

In a one-dimensional Fickian model, diffusive flux is `J = −D dC/dx`. Here `C` is concentration (mol/m³), `x` is position (m), `D` is diffusivity (m²/s), and `J` is the amount crossing each unit of area per unit time (mol/(m²·s)). The minus sign makes the flux point down the concentration gradient. This is a **spatial** slope, unlike velocity, which is the slope of position against **time**.

With a linear concentration profile, uniform diffusivity, and no bulk flow in the model, use `ΔC/Δx` for the slope. The first law gives the local flux for a given profile; finding how that profile evolves also requires a mass balance, initial and boundary conditions, and an appropriate model for diffusivity.

## Learn first

- **Required for the worked example:** Read a [graph's axes](cartesian-coordinates.md), calculate change divided by interval, and track units.
- **Recommended for the full equation:** The [Calculus slope exercise](calculus.md#from-average-to-instantaneous-velocity). A derivative is not needed to finish the linear example.

## Worked example

A hypothetical flat layer is **0.010 m** thick, with concentration **2.0 mol/m³** on the left and **0.5 mol/m³** on the right. Take `D = 2.0 × 10⁻⁹ m²/s` as a supplied example value, not a property of a particular material.

- Take positive `x` to the right. The slope is `(0.5 − 2.0)/0.010 = −150 mol/m⁴`.
- The diffusive flux is `−(2.0 × 10⁻⁹)(−150) = +3.0 × 10⁻⁷ mol/(m²·s)`: to the right.
- **Try it:** Double the layer thickness and hold the boundary concentrations and diffusivity fixed. With the linear profile assumption, the flux halves. It does not mean all diffusion processes simply take twice as long.

## Next step: changing concentration

Use [Fick's second law](ficks-second-law.md) when the concentration profile itself changes with time. The first law gives flux; local conservation of material gives the time evolution.

## Connections

- [Diffusion](../03-discoveries-and-theories/diffusion.md): the physical process this equation models.
- [Calculus](calculus.md): compare the meaning of a spatial slope and a time slope.

## Sources

- [Adolf Fick, “On liquid diffusion” (1855)](https://doi.org/10.1080/14786445508641925).
- [MIT OpenCourseWare: diffusion and flux](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/reactions-and-kinetics/24-diffusion/).
