---
id: MAT-0003
type: mathematics
name: Calculus
fields: [mathematics, mechanics]
status: developing
---

# Calculus

Differentiation measures instantaneous rate of change. Integration accumulates change across an interval. In mechanics, the derivative of position is velocity, and the derivative of velocity is acceleration. Integrating velocity over time gives net displacement, not necessarily total distance traveled.

## Historical development

[Newton](../02-people/isaac-newton.md) developed his method of fluxions in the mid-1660s. [Leibniz](../02-people/gottfried-wilhelm-leibniz.md) developed a distinct approach independently and published his [differential method](../09-research-and-sources/primary-sources/leibniz-nova-methodus.md) in 1684. Earlier work on tangents, areas, and infinite series preceded both authors. The notation and limit-based exposition students use today should not be read back into either author's seventeenth-century text.

## Before / after

- **Before:** Problems about tangents and areas predate Newton and Leibniz. Fermat's tangent methods and Barrow's work are useful context, not modern limit-based calculus.
- **Alongside:** Newton and Leibniz developed distinct approaches. Newton's early private work and Leibniz's 1684 publication are separate milestones, not a single date of invention.
- **After:** In the nineteenth century, Cauchy helped put calculus on a more systematic limit-based footing. [Historical overview](https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/)

## From average to instantaneous velocity

**Learn first (required for this exercise):** Read the axes of a [position–time graph](cartesian-coordinates.md), find the signed change in position, and divide by elapsed time.

**Recommended:** Read function notation such as `s(3)` and explain what a negative slope means. A formal definition of a limit is useful for the next lesson, not required to try the table.

Let `t` be the numerical time in seconds and `s(t)=t²` the numerical position in meters. Starting at 3 seconds, compute `[s(3+h)−s(3)]/h`:

| Interval length h (s) | Average velocity to the right of 3 s (m/s) |
| ---: | ---: |
| 1 | 7 |
| 0.1 | 6.1 |
| 0.01 | 6.01 |

**Try the other side:** The average velocity from 2.9 to 3.0 seconds is **5.9 m/s**. Both sides tend to **6 m/s**. The limit of the average rate, when it exists, is the instantaneous rate. Do not substitute zero into the difference quotient. [OpenStax: defining the derivative](https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative).

## Used in

- **Mechanics:** Differentiate position with respect to time to get velocity; use accumulation to recover net displacement from velocity. Follow [universal gravitation](../03-discoveries-and-theories/universal-gravitation.md) for the historical motion problem.
- **Transport in materials and living systems:** Differentiate concentration with respect to position, not time, to get a gradient. [Fick's first law](ficks-first-law.md) turns that gradient into a [diffusion](../03-discoveries-and-theories/diffusion.md) flux prediction.
- **Connect the two:** Both use slopes, but m/s describes motion and mol/m⁴ is a concentration gradient. The similarity is mathematical, not physical equivalence.

## Worked example

Let position be `s(t) = t²` meters with `t` in seconds. Velocity is `v(t) = 2t` meters per second; acceleration is `a(t) = 2` meters per second squared. At three seconds, velocity is 6 m/s and acceleration is 2 m/s². Integrating velocity from zero to three seconds gives a displacement of nine meters.

## Connections

- `connected-to` → [Universal gravitation](../03-discoveries-and-theories/universal-gravitation.md), an application of mathematical reasoning about changing motion.
- [Calculus and diffusion connection tree](../07-connections/concept-trees/calculus-and-diffusion.md): typed, sourced links behind the examples.

## Sources

- [MacTutor, A history of the calculus](https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/).
- [Leibniz's 1684 differential calculus paper](../09-research-and-sources/primary-sources/leibniz-nova-methodus.md).
- [Crash Course #17: Newton and Leibniz](https://thecrashcourse.com/courses/newton-and-leibniz-crash-course-history-of-science-17/) · [Our learning-path notes](../01-learning-paths/crash-course/17-newton-and-leibniz.md).
