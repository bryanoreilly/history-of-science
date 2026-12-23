---
name: hos-index-lookup
description: Find canonical HoS records, source references, external IDs, relationships and validation diagnostics without reading the entire Markdown repository.
---
Read tools/atlas-index/README.md. Build the index from a clean pinned checkout if absent or stale. Use `query.py find` with a bounded result limit, then read only relevant source paths. Use `related` and `sources` with canonical ID; distinguish explicit edges from cross-references. Use `audit` to inspect external identities; review possible duplicates manually. Run the existing build and tests before release. Do not treat generated data as canonical.
