---
id: CT-0005
type: connection-tree
name: Building the periodic table
status: developing
---

# Building the periodic table

## Scope

A Chapter 3 pilot for showing historical context without confusing chronology, documented influence, independent work and experimental confirmation. The [Periodic table record](../../03-discoveries-and-theories/periodic-table.md) remains the canonical idea page. The [learning path](../../01-learning-paths/the-disappearing-spoon/chapter-3/README.md#the-periodic-table-in-context) is the reading view.

## Nodes

- [Antoine-Laurent Lavoisier](../../02-people/antoine-laurent-lavoisier.md)
- [Stanislao Cannizzaro](../../02-people/stanislao-cannizzaro.md)
- [Dmitri Mendeleev](../../02-people/dmitri-mendeleev.md)
- [Julius Lothar Meyer](../../02-people/julius-lothar-meyer.md)
- [Periodic table](../../03-discoveries-and-theories/periodic-table.md)
- [Germanium](../../12-chemistry-and-elements/elements/germanium.md)

## Relationships

Read each row from left to right. Evidence and source belong to the claim, not just to the linked page. Do not infer new claims by joining rows: Cannizzaro's documented influence on Mendeleev is not evidence that Cannizzaro designed the table.

```text
REL-0001 | PER-0030 | historical-context-for | CON-0101 | Lavoisier's 1789 list asked what counted as a simple substance; it did not organize the elements by periodic recurrence. | https://web.lemoyne.edu/Giunta/lavtable.html
REL-0002 | PER-0045 | influenced | PER-0044 | In his 1889 lecture Mendeleev recalled Cannizzaro's arguments at Karlsruhe in 1860 and credited comparable atomic weights as a basis for generalization. | https://web.lemoyne.edu/giunta/EA/MENDELann.HTML
REL-0003 | PER-0044 | developed | CON-0101 | Mendeleev's 1869 table combined atomic weights and chemical resemblance and flagged gaps; this is about his periodic system, not modern atomic-number ordering. | https://web.lemoyne.edu/Giunta/ea/MENDELEEVann.HTML
REL-0004 | PER-0046 | independently-paralleled | PER-0044 | Meyer published a partial table in 1864 and used atomic volume to show periodic patterns in 1870. He developed his own classification rather than extending Mendeleev's. | https://www.sciencehistory.org/education/scientific-biographies/julius-lothar-meyer-and-dmitri-ivanovich-mendeleev/
REL-0005 | CON-0101 | predicted | ELM-0032 | Mendeleev predicted a silicon-like element; in 1886 Winkler's germanium gave chemists an independent test of that prediction. | https://periodic-table.rsc.org/element/32/germanium
```

## Using this in a lesson or a game

- **Before / Alongside / After** is a curated reading order, not a relationship type. A link's verb supplies the meaning.
- The same row can render in both directions. Germanium can show “predicted by Mendeleev's periodic system” without another relationship row.
- A generated index can carry the ID, path, evidence, and source into a website or game. This pilot does not designate all chronological neighbors as prerequisites, or classify all discoveries as “big.”

## Open questions

- Can a second lesson reuse the same pattern without special-case mapping?
- Which recurring relationships belong in the global vocabulary, and which should remain navigation labels?
