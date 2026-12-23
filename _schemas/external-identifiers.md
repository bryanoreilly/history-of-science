# External identifiers (optional, additive)

Canonical IDs and record paths are immutable. Existing `enrichment.wikidata_id` is supported. New verified external IDs can be recorded as an optional mapping whose values are strings:

```yaml
external_ids:
  wikidata: Q123
  doi: "10.0000/example"
```

The values above are illustrative placeholders, never actual record data. Supported keys: wikidata (QID), doi, orcid, pubchem_cid, cas, geonames, youtube (case-sensitive video ID). Verify exact identity before adding; retain source URL and retrieval date in prose/enrichment with the evidence. Do not attach an isotope or compound ID to an elemental identity unless the identifier actually denotes that element. Prefer the existing enriched QID, do not overwrite it silently. Duplicate external identity claims are warnings for human review, not automatic merges. A book edition, video and chapter may legitimately share source identity: clarify the record role before changing an ID.
