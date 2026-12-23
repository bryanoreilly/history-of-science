# Research routing and evidence hierarchy

1. **Local first:** resolve canonical entities, aliases, source records and previous claims with the index. Existing records save context but are not automatically more accurate than stronger evidence.
2. **Claim-specific authority:** use a standards body or authoritative measurement dataset for quantities, terminology and identifiers; a primary paper, patent or original historical document for discoveries and experiments; scholarly history and institutional archives for interpretation.
3. **Corroborate:** use peer-reviewed literature and authoritative institutions; record conflicting measurements or historical claims and conditions. Preprints are labeled as such.
4. **Discovery aids:** Wikidata/Wikipedia, DOI metadata and citation indexes help resolve identity and discover original references. A database link alone does not validate all claims.
5. **General web search:** fill remaining gaps using targeted names, dates, exact publication titles, DOI, historical locations and property conditions. Do not substitute AI summaries for original evidence.

The [categorized resource map](../developer-roadmap/resources.md) and [machine-readable registry](../developer-roadmap/resources.json) provide starting points and learning-source-specific queries. Use `python tools/atlas-index/query.py route "Disappearing Spoon"` or `route "YouTube"` to retrieve compact recommendations. These resources are not automatically citations. For each actual source, record what was accessed, locator, date, URL/DOI, author/title, supporting claim, reliability and reuse limits; create/reuse canonical source records when useful.

For learning paths, match exact book edition/chapter or case-sensitive video ID before new records. Official creator captions first; public third-party transcripts only with coverage/accuracy noted; if unavailable, produce a labeled metadata-only stub. Do not invent a transcript or infer completion. Link all verified related concepts, people, places, elements, technologies, math prerequisites and canonical sources. Historical association and map coordinate provenance are distinct.
