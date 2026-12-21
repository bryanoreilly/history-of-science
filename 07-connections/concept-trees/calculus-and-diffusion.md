---
id: CT-0006
type: connection-tree
name: From slopes to diffusion
status: developing
---

# From slopes to diffusion

## Scope

A second small relationship pilot. [Calculus](../../06-mathematics/calculus.md#from-average-to-instantaneous-velocity) starts with a graph and a time slope; [Diffusion](../../03-discoveries-and-theories/diffusion.md) reuses the math with a spatial slope. Keep lesson readiness in the lesson's **Learn first** section, not in broad rules that every reader must follow. Keep optional readings and videos in **Sources** or **Related Links** rather than treating them as another curriculum mode.

## Nodes

- [Calculus](../../06-mathematics/calculus.md) and [Fick's first law](../../06-mathematics/ficks-first-law.md) and [Fick's second law](../../06-mathematics/ficks-second-law.md)
- [Newton](../../02-people/isaac-newton.md) and [Leibniz](../../02-people/gottfried-wilhelm-leibniz.md)
- [Diffusion](../../03-discoveries-and-theories/diffusion.md), [oxygen](../../12-chemistry-and-elements/elements/oxygen.md), and [silicon](../../12-chemistry-and-elements/elements/silicon.md)

## Relationships

```text
PER-0013 | developed | MAT-0003 | Newton developed methods of fluxions in the mid-1660s. This is a development milestone, not a publication date. | https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/
PER-0029 | independently-paralleled | PER-0013 | Leibniz developed his own approach and published his differential method in 1684. | SRC-0021
MAT-0004 | uses-mathematics | MAT-0003 | Fick's law uses a spatial derivative of concentration. The motion lesson uses a time derivative of position; the two slopes have different units. | https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/reactions-and-kinetics/24-diffusion/
MAT-0005 | built-upon | MAT-0004 | Combining the local flux law with conservation of solute gives the diffusion equation under constant diffusivity and no sources or sinks. | https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/dcf09f6e9e48390c841f7603c6fbd774_manual4.pdf
MAT-0005 | uses-mathematics | MAT-0003 | The time derivative and second spatial derivative describe the evolution of a concentration profile. | https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/dcf09f6e9e48390c841f7603c6fbd774_manual4.pdf
CON-0105 | modeled-by | MAT-0005 | With constant diffusivity and appropriate boundary and initial conditions the diffusion equation predicts changes in concentration over space and time. | https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/dcf09f6e9e48390c841f7603c6fbd774_manual4.pdf
CON-0105 | modeled-by | MAT-0004 | The first law predicts local diffusive flux from a known concentration gradient and diffusivity in a Fickian model. | https://doi.org/10.1080/14786445508641925
ELM-0008 | transported-by-diffusion | CON-0105 | Oxygen diffuses across the respiratory membrane; partial pressure is the relevant driving difference in gas exchange. | https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange
CON-0105 | used-with-material | ELM-0014 | Diffusion describes the redistribution of dopant atoms in a silicon crystal under appropriate processing conditions; the silicon is the host. | https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/reactions-and-kinetics/24-diffusion/
```

## What can the reader do?

- **Journey:** Read the [Before / After context](../../06-mathematics/calculus.md#before--after) without having to solve an equation.
- **Academic:** Compare a [time slope](../../06-mathematics/calculus.md#from-average-to-instantaneous-velocity) with a [spatial slope](../../06-mathematics/ficks-first-law.md#worked-example) and explain why their units differ.
- **Engineering Sandbox:** Change the thickness in the diffusion example while holding the two boundary concentrations fixed. Explain why the simple result does not account for water movement toward a plant root.

The agriculture example points to a source for now. Add a canonical plant mineral-nutrition record only when we have enough to teach from it, rather than creating a placeholder to complete the graph.
