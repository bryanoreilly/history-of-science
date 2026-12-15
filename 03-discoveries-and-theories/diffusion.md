---
id: CON-0105
type: discovery
name: Diffusion
fields: [chemistry, physics, biology, agriculture, engineering]
status: developing
---

# Diffusion

## Start here

Even when a fluid is still, its molecules move. With more of one species in one region than another, random motion can cause net transport from the higher concentration toward the lower one. At equilibrium, motion does not stop; there is no net diffusive flux. Diffusion is not the same as **bulk flow**, which carries material with the moving fluid.

## Learn first

| Route | Required | Recommended |
| --- | --- | --- |
| Explain diffusion | Understand concentration as amount per volume. | Sketch a particle picture of two regions at different concentrations. |
| Predict flux in a simple layer | Read axes and use change per distance with units. | [Calculus: compare average and local slopes](../06-mathematics/calculus.md#from-average-to-instantaneous-velocity). |

## Before / after

- **Before:** Thomas Graham measured the spread of dissolved substances and compared their rates. [Graham's 1850 report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5185360/pdf/#page=7).
- **1855:** Adolf Fick put liquid diffusion into mathematical form, drawing an analogy with the mathematics of heat conduction. [Fick's paper](https://doi.org/10.1080/14786445508641925).
- **Use next:** Compare diffusion in liquids with transport through a solid or across a membrane. Do not assume they share a single diffusivity or that diffusion is the only mechanism.

## Modeled by

[Fick's first law](../06-mathematics/ficks-first-law.md) links concentration slope to diffusive flux. The worked example predicts what happens to the flux when a model layer gets thicker. Start there before introducing the time-dependent diffusion equation.

## Selected uses across fields

| Field | Problem or use | Where the analogy stops |
| --- | --- | --- |
| Biology and physiology | [Oxygen](../12-chemistry-and-elements/elements/oxygen.md) crosses the thin lung exchange surface. | In the gas-exchange model, the oxygen partial-pressure difference matters; ventilation and blood flow sustain exchange and are not diffusion. [OpenStax](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange) |
| Agriculture | Dissolved phosphate can move through soil water toward roots as uptake draws down the concentration near the root. | Soil water, interactions with solids, root interception, and bulk water movement can change what reaches roots. [Iowa State Extension](https://crops.extension.iastate.edu/encyclopedia/phosphorus-basics) |
| Materials engineering | Dopant atoms can redistribute within crystalline [silicon](../12-chemistry-and-elements/elements/silicon.md), affecting the electrical properties of chip regions. | A solid is not a stirred fluid. Diffusivity depends on the material and temperature, and the simple uniform-layer example is not a fabrication recipe. [MIT solid-state chemistry](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/reactions-and-kinetics/24-diffusion/) |

## Try it

A hypothetical film separates two regions with different concentrations. Which way does material diffuse? If the film gets twice as thick and both concentrations stay fixed, what happens to flux in the simplified linear model? Then name a reason the same estimate might not describe root uptake.

See the [worked answer](../06-mathematics/ficks-first-law.md#worked-example) and the [relationship pilot](../07-connections/concept-trees/calculus-and-diffusion.md).
