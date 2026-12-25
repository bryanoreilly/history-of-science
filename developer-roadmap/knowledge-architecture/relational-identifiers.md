# Relationship identifiers and semantics

The [implemented v1 contract](../../_schemas/relational-records.md) defines REL-####, explicit direction, permitted predicates and compatibility. Existing PER, CON, EXP, TEC, MAT, PLC, SRC, ELM, CMP, MIX and CT identities never change. External IDs are additional identity evidence, not automatic merge keys.

Convert the five sourced periodic-table rows in [CT-0005](../../07-connections/concept-trees/periodic-table.md) first. Stable ID stays unchanged when evidence text changes. Old row hashes remain until each claim is reviewed and converted in place. Reject colliding permanent IDs, duplicate migrated assertions, dangling endpoints and prerequisite cycles. A future multi-citation schema will attach separate evidence items, qualifiers, review state, date and version history to the same relationship; don't invent or mark these fields as enforced today.

New published assertions require clear direction and evidence. Prefer specific validated predicates over connected-to; show inverse labels as views, not new authoritative rows. Chronological adjacency and suggested reading order never establish influence. Keep symmetric collaboration/independent-parallel claims once.
