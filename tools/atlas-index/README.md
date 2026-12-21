# Atlas relational index — prototype

The Markdown repository is the authoritative, human-readable source. This tool builds a derived SQLite database and JSON index. No canonical Markdown is edited and no live Site is published by this workflow.

## Build locally

From the repository root (Python 3.10+ with SQLite FTS5 support):

```bash
python -m pip install -r tools/atlas-index/requirements.txt
python -m unittest discover -s tools/atlas-index/tests -v
python tools/atlas-index/build.py
```

Generated files (ignored by Git):

- `build/atlas/history-of-science.sqlite` — relational snapshot; open in DB Browser for SQLite or use Python's sqlite3.
- `build/atlas/atlas-index.json` — selected structured fields and cross-references for a future static Atlas integration.
- `build/atlas/manifest.json` — source commit, schema version, counts and validation report.
- `build/atlas/validation-failed.json` — failure diagnostics, when applicable; a failed build does not replace the previous good snapshot.

The GitHub Actions workflow builds on pushes to the review branch and main, pull requests, and manual dispatch. Its downloadable artifact contains the generated snapshot. It does not deploy the Atlas. After review, adjust the temporary review-branch trigger if desired.

## Data contract

An entity uses its existing canonical ID as its primary key. Preserve its type, name, source path, status, original front matter and body. Entity labels, dates, place and birthplace coordinates and licensed media are stored separately. The FTS5 index provides full-text search.

Explicit five-column relationship rows in connection trees become typed edges, with foreign keys, evidence, citation, origin filename and line. The edge key is generated from the complete row and deduplicates identical claims; it is not a permanent canonical REL ID and changes if evidence changes. Ordinary Markdown hyperlinks are cross-references only, not inferred semantic relationships. Dates remain raw; a sortable year is populated for exact unsigned year or ISO date values only. No chronological influence or prerequisite is inferred from links or years.

Prototype limits: root and numbered knowledge directories only; schemas and templates are not entities. Other prose-level relationships and learning prerequisites are not yet extracted. Markdown links use a deliberately simple inline-link parser; reference-style links and anchors are not fully validated. The SQLite index is not a public release until privacy, source validation, licensing, and Site integration are reviewed.

## Query examples

```sql
SELECT id,name,type FROM entities WHERE id='CON-0105';
SELECT source_name,predicate,target_name,evidence,citation
FROM relationship_details
WHERE source_id='CON-0105' OR target_id='CON-0105';
SELECT id,name FROM entity_search WHERE entity_search MATCH 'diffusion';
SELECT id,name,symbol,atomic_number FROM elements ORDER BY atomic_number;
```

## Next: visual query explorer

A future Science Atlas view can show the search results, provenance and related entity graph; provide a timeline and map using date and location rows; and display query duration, indexed record count, source revision, and the difference between indexed lookup and a representative Markdown scan. Do not equate this with AI latency without actual measurements. First test a static JSON integration; browser SQLite/WASM or a read-only API can be evaluated separately.
