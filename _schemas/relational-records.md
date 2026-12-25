# Stable relationships and historical events — v1

Additive standard. Existing entity IDs, file paths and legacy five-column rows remain valid. IDs are never renumbered or recycled. Reserve new IDs against the full index and all REL rows in the proposed change. The numeric suffix is an identifier, not a date or rank.

## Relationships

In a canonical connection-tree Markdown file, prefer a six-column row for newly researched claims:

```text
REL-0001 | source-id | predicate | target-id | evidence | source
```

The example ID is illustrative; consult the actual inventory. The permanent REL ID names the assertion, independent of citation wording. A single authoritative row may carry multiple supporting references in its evidence/citation; separate structured evidence items and claim-level identifiers are future additions. Do not change the endpoints or direction of an assigned ID to mean another assertion; retire/supersede it through review. Repeated identical rows are not additional assertions; a reused REL ID with different content is an error. Convert old rows gradually, in place, never duplicate them as new rows. Legacy hash keys are not stable IDs.

Canonical predicates stay hyphenated. Inverse display names are derived, not duplicate edges:

| Desired meaning | Canonical storage / direction |
| --- | --- |
| influenced_by | A influenced B → B influenced by A |
| builds_upon | B built-upon A |
| challenged | B challenged A |
| experimentally_confirmed | EXP experimentally-confirmed CON, evidence and limitations |
| requires_knowledge_of | Target learner competency required by source: A requires-knowledge-of B |
| enabled_technology | Scientific/technical A technologically-enabled B |
| collaborated_with | A collaborated-with B; symmetric display |
| historical_context_for | A historical-context-for B; chronology/context only |
| occurred_at | Event → place, with role, date and historical association |
| uses_mathematics | Topic → mathematical tool |

Existing more general confirmed/experimentally-demonstrated predicates stay unchanged unless a curator confirms precise semantics. No automatic rewriting of legacy meaning. Learning prerequisites are directed, distinct from chronology, and must be acyclic; cite the learning rationale. Evidence beyond existence of a citation is an editorial check.

## Historical event

EVT-#### record in 00-master-timeline/events/. Use name, type: historical-event, status, date (quoted if approximate), date_precision (day/month/year/range/approximate/unknown), date_certainty (established/approximate/disputed/traditional/unknown), event_kind, participants (canonical person IDs), places (list of {place_id, role}), related_ids, source_ids. Use explicit place_gap if no verified place association; do not invent coordinates. Use change notes to clarify disputed dates and separate observation, publication, experiment and later application. Source and map location are separate claims. Link every referenced record in prose.

The index validates endpoint types, references, dates' presence/precision labels, and known/unknown location choice. It does not infer a date/causal edge from a name, nor adjudicate historic evidence. Dates with incomplete precision remain textual and are not forced into a precise timeline date.
