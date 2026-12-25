# Connection Vocabulary

Use typed relationships instead of generic related-to links.

## Relationship Types

- influenced
- developed
- developed-by
- built-upon
- built-upon-by
- challenged
- confirmed
- disproved
- predicted
- observed
- observed-by
- observed-with
- experimentally-demonstrated
- mathematically-enabled
- technologically-enabled
- technologically-enabled-by
- led-to
- includes
- part-of
- used
- used-by
- used-in
- supported
- supported-by
- defended-by
- challenged-by
- introduced
- introduced-by
- located-on
- located-in
- connected-to
- contemporary-of
- collaborated-with
- studied-under
- studied-at
- taught
- worked-at
- published
- published-in

## Edge Format

```text
source-id | relationship | target-id | evidence | source
```

## Chapter 3 pilot terms

- `historical-context-for`: Earlier work is useful context for the target. Does not assert that the later researcher knew or used it.
- `independently-paralleled`: Two parties independently pursued related work. Store once; show from either end. Does not imply priority, mentorship, or influence.

## Calculus and diffusion pilot terms

- `uses-mathematics`: The target supplies a specific mathematical tool used in the source, not necessarily a historical influence.
- `modeled-by`: The target equation or model makes a prediction about the source under stated conditions.
- `transported-by-diffusion`: The source species is transported by diffusion in the cited setting.
- `used-with-material`: The target is the host or working material for the stated application. Name its role in the evidence.

## Knowledge-engine v1 additions

- `experimentally-confirmed`: A specific experiment supplies evidence for the target claim within the stated conditions.
- `requires-knowledge-of`: Pedagogical dependency from learning topic to prerequisite, not a historical causal relationship.
- `occurred-at`: Event to historically associated place; preserve role, precision and evidence.

Prefer the optional stable six-column REL row in [relational records](relational-records.md). Legacy five-column rows continue unchanged.
