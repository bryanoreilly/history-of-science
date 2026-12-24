# Biography and Media Enrichment

For every person record, preserve the canonical ID and curate `born`, `died`, and `birthplace` when evidence supports them. Use `enrichment` for auditable source evidence. Do not overwrite curated metadata with conflicting claims.

- `wikidata_id`, `wikidata_url`, `wikipedia_url`, `retrieved`: identity and provenance.
- `birth_claims`, `death_claims`: original Wikidata timestamp, precision, calendar item ID, rank, qualifying evidence, display string and year. Wikidata P569/P570. Missing death data does not establish living status.
- `birthplaces`: P19 place candidates; each has canonical Wikidata item, label, source, P625 latitude/longitude, precision, coordinate source and Google Maps URL when available. Coordinates represent the named place, not necessarily the exact building. Retain competing claims and link an existing canonical place when available.
- `media`: exact Commons filename, source file page URL, original image URL, license, license URL if supplied, attribution, caption and kind. Real specimens, ores, compounds, discharge tubes, applications, historical art, photographs and disputed portraits must be differentiated. Reject misattributed portraits or unverified licensing. Do not invent an image.
- `media_note`, `review_flags`, `additional_sources`: unresolved identity, competing evidence, uncertainty and supplementary reference sources.

Dates preserve original calendars and precision; use year-only or approximate dates for uncertain records rather than fabricate a full date. Source dates can be displayed alongside curated dates. Never merge automatically based on Wikidata alone.

Repeat this enrichment check for each new biography or element. Keep media URLs and attribution in GitHub rather than duplicating binary assets; hosting may cache appropriately sized thumbnails. Before publication, validate YAML, canonical ID uniqueness, relative links, coordinate ranges, and individual file-page license.

Use the [media search ladder](learning-path-visual-links.md#media-search-ladder) before concluding that an image is unavailable; document each source and retain link-only access for uncertain rights.
