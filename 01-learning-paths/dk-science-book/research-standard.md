# DK Science Book — research, narrative and biography standard

[Timeline](timeline.md) · [Book source](../../09-research-and-sources/books/dk-the-science-book.md) · [Biography queue](biography-queue.md) · [Repository research routing](../../09-research-and-sources/research-routing.md)

## Record identity and scope

- One stable learning entry for each featured idea, and one canonical biography per independently resolved person (not one biography per book, era, attribution or spelling). The six `DK-SCI-ERA-01` through `DK-SCI-ERA-06` records are navigation guides; the 108 `DK-SCI-0001` through `DK-SCI-0108` records preserve the photographed book order. Do not renumber when another edition is studied.
- Every DK idea uses ordinary learning-entry front matter plus a bounded optional `dk` mapping: `era_id` (existing era record ID), `book_page` (positive integer starting page in the reviewed contents), `credited_people` (ordered list of mappings containing `name` as printed and `person_id` only for a verified existing canonical biography). The standard `sequence` is book order, not historical date. The Atlas derives the timeline from these fields; no duplicate authoritative database.
- Display short original topic labels, edition/page locator and credited names. If the physical edition is later identified, preserve existing source identity and note variants; do not make up locators or silently reassign IDs. Use a different date field only when an actual event date is researched and the schema supports it. Never infer exact chronology or historical causality from book sequence, era bands or birth dates.
- Keep editorial status (stub/developing/reviewed/well-sourced) separate from a learner's completion. A contents-only stub must not claim a source-specific narrative, give an invented date or display a false audio summary.

## Evidence ladder and accuracy checklist

1. Identify the specific spread, printed page range, edition/ISBN if available, and user's question. Distinguish directly examined pages from catalog/contents metadata and independent research. The book supplies a route into science, not final proof of a claim.
2. Query the HoS index by canonical ID, normalized title/name, aliases and authoritative identifiers; inspect existing records and sources before allocating IDs. Match original publications, papers, patents or laboratory records where accessible; prefer reputable institutional/academic histories for context and contested priority; verify scientific explanations with current reputable academic or standards sources. Search the cited original instead of using an unsourced summary. Do not claim primary-source access without actually examining it.
3. Cite the evidence close to each substantive claim and map source records to the canonical research catalog. Record author, title, DOI/stable URL, publication date, exact page/section/figure/locator, access date and what was examined. Separate contemporary interpretation from hindsight. Record uncertainty and competing accounts rather than smoothing them away.
4. Identify the actual contribution: observation, hypothesis, theory, instrument, experiment, mathematical result, or application. Verify date, historical site, method, measurement, evidence and downstream impact separately; check for predecessors, collaborators, independent discoveries and later revisions. Avoid single-hero myths. Explain what the evidence did and did not establish.
5. Verify historical geography and its role/date with a separate source for coordinates and precision. Reuse canonical place IDs and map links. Do not infer a lab from a city or create a speculative map pin.
6. For biographies, resolve name variants and identities against existing person IDs, Wikidata identifiers and authoritative histories; document precision and disputed birth/death dates, educational institutions, career, collaborators and historical places. Use vetted, attributed openly licensed portraits or depictions only; leave absent when unverified. See [person template](../../_templates/person.md) and [geography schema](../../_schemas/geography-and-coordinates.md).

## Compelling original narrative

Answer a central question in the first paragraph. Put the discovery in the learner's world: what did people believe, what puzzled investigators, what instruments/mathematics were possible, and why did it matter? Introduce the person through documented circumstances, motivations and obstacles, not invented dialogue, feelings or scenes. Show the chain from observation to test to interpretation; explain the science in plain language, then give the more rigorous version and limits. End by connecting the result to a concrete later technology, theory or unresolved question.

Use the exact `## Listening summary` heading for substantially researched entries. Write original, self-contained spoken prose with a clear question, turning point, evidence and synthesis (generally 450–1,200 words for substantial entries; length should fit evidence). Add deeper sections, visuals, equations, examples, tables, citations and exercises outside the listening summary; follow the [listening standard](../listening-summary-standard.md) and [learning-entry template](../../_templates/learning-path-entry.md). Never reproduce extended protected book text or scans.

## Pertinent connections, not an indiscriminate link list

- **Before:** directly evidenced precursors, observations, tools, math and competing views; distinguish historical dependency from useful teaching context.
- **At the discovery:** person(s), dated place(s), experiment, measurement, evidence, theory and method. If a claim of influence/confirmation is not sourced, retain only a plain study link or unresolved research question.
- **After:** documented tests, challenges, refinements, enabling applications, and genuinely relevant related ideas across physics, chemistry, biology, mathematics and engineering.
- **Learn first:** name the smallest set of prerequisite concepts and mathematical skills, distinguish essential from optional advanced work, give the rationale and one original exercise with units/assumptions/answer check. Avoid cyclic prerequisites.
- Use typed edges only with supported predicates, direction, precise evidence and cited source under the [connection vocabulary](../../_schemas/connection-vocabulary.md); use ordinary Markdown links for navigation. Backlinks are derived rather than duplicate authoritative edges. The list of featured names is not a declaration of exclusive credit.
- Links should resolve to canonical record pages and IDs. Keep chapter-specific storytelling in the entry; put the reusable general biography, concept, experiment, technology or place facts in their canonical records.

## Release gate

A reviewed entry needs actual source locators and independent corroboration, narrative and explanation, relevant identity and geography checks, explicit uncertainties, prioritized relationships and prerequisites, updated source and navigation links, and validation of YAML, unique IDs, relative links, graph endpoints, evidence and media provenance. Follow the existing repository PR and review workflow and run its automated tests and index build; document unavailable material. Refresh the Atlas from the approved main revision without claiming incomplete entries have been researched.
