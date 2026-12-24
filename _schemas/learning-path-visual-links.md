# Learning-path links and visual enrichment

## Canonical linking

Every unambiguous occurrence of an existing biography in the listening summary and reading notes should be an ordinary relative Markdown link, not an HTML anchor or a second biography. Link full names and later unambiguous surnames (including possessives, with the suffix outside the link). Do not link pronouns, ambiguous surnames, names inside quoted source titles, or names without a verified canonical ID. Preserve existing links and avoid nested links. Link important element, compound, mixture, place and concept records where they exist. Text inside links must remain natural spoken prose.

## First-mention illustrations

Atlas should resolve a person's first explicit biography link in a learning-path listening summary to the canonical person's vetted media metadata and render a compact portrait after that paragraph, once per person per summary. No duplicate photo on subsequent mentions; use a real historical photograph when possible. If only a verified historical depiction exists, label it accurately. Captions, credit, license, and source link are visual-only and excluded from speech. Never render an unreviewed external image automatically. If no approved image exists, keep the biography link and a discreet source link rather than a blank portrait or fabricated photograph. This is a rendering contract, not a new mandatory YAML field.

## Media search ladder

1. Inspect the canonical record, prior provenance, Wikidata P18, and the exact Commons file page.
2. Search Wikimedia Commons by full name, aliases, dates, and institution; check individual rights, creator, identity, publication history, exact original asset URL.
3. Search primary archive catalogs, such as a university archive, Science History Institute, Library of Congress, Smithsonian or national library. Inspect the actual rights statement and use terms, not a search snippet or aggregator alone.
4. Prefer verified public domain, CC0, or CC BY/CC BY-SA with required attribution. No known copyright is a qualified rights statement, not conclusive proof of public domain; if reliable reuse permission cannot be established, link the archive only and document why. Reject ambiguous identity and inaccurate or AI-generated historical portraits.
5. Record attempts, actual source file and URLs, creator/unknown, date precision, license URL, caption and media kind; store once in the biography. Reuse only approved metadata and compatible cached thumbnails. Original scientific diagrams must identify source facts, illustrative assumptions and authorship.

## Proposed compounds and mixtures standard (pilot, no ID migration)

Within Chemistry & Elements, propose sibling `compounds/` and `mixtures/` collections, distinct from elements. A compound may have a molecular formula, accepted connectivity (SMILES/InChI/CID where supported), structure, properties with conditions, hazards, historical uses, element links, evidence and original or licensed illustrations. Network solids require structural units rather than fictitious independent molecules. A mixture records components, variable composition ranges, mass/volume/mole basis, specification and conditions, intended use, provenance and a conceptual blend diagram; never assign a single molecular formula to gasoline, alloys or solutions. Do not give unsafe formulation or handling instructions. Stable CMP and MIX IDs, new canonical types and index validation are a proposed extension requiring schema review; use existing linked explanatory guides until approved.

Pilot: [Fuel chemistry comparison](../12-chemistry-and-elements/fuel-composition-comparison.md). Draw molecular structures based on verified connectivity and distinguish conceptual proportion diagrams from molecular structures. Never imply that historical leaded gasoline is ten percent lead.
