# Developer roadmap — History of Science Knowledge Engine

Markdown and Git remain canonical; agents reason and synthesize while deterministic tools perform lookup and validation. The roadmap is a living developer reference, not a scientific record.

[Research and repository resource registry](resources.md) · [Knowledge standards](standards.md) · [Research routing](../09-research-and-sources/research-routing.md) · [SQLite index and CLI](../tools/atlas-index/README.md)

## Baseline audit (2026-12-23)

Pinned main `d540a2399c31d8d8d4a930c5e9d0ff56f2f6ecbd`: 317 indexed-scope Markdown files; 274 canonical entities, 61 typed edges, 1,147 cross-references, 99 locations; 3 tests passed, no index errors or warnings. Existing enrichment provided 55/56 person and 5/14 element Wikidata IDs, with no repeated entity QIDs. The prior Atlas snapshot had 254 records at `87e5a3d`. No prior root AGENTS.md, query CLI or dedicated source registry. Index already used SQLite/FTS5 and generated JSON; CI existed. Prior snapshot and current repository are separate releases.

## Architecture and ingestion

Phone/book/video → resolve source and entity identity through index → route to source-specific evidence → original notes, verified place/source records and typed relationships → deterministic validation + PR → approved main → generated SQLite/JSON → Atlas (separate verified publish).

## Status register

Implemented = initial bounded implementation exists; partial = foundations only. Proposed work is not a claim of production integration.

| ID | Workstream | Status | Evidence and next step |
| --- | --- | --- | --- |
| KE-01 | Architecture and ingest | implemented | Use Markdown as canonical records; SQLite/FTS5 and JSON are derived. Intake resolves existing records, routes source searches, maps evidence, validates and releases. Evidence: AGENTS.md; tools/atlas-index; scoped curator guides. Next: Keep existing skill workflows; no separate canonical database. |
| KE-02 | GitHub projects to evaluate | partial | Categorized external repository map; review license, provenance, scripts, permissions and dependency pins before adopting. Evidence: developer-roadmap/resources.json. Next: Audit individual candidates; none installed or trusted automatically. |
| KE-03 | Scientific source registry | implemented | Category-based authoritative research resources and source-specific routing, with a clear web-search fallback. Evidence: developer-roadmap/resources.json; 09-research-and-sources/research-routing.md. Next: Add API access notes and evidence from future use; registry is not a citation catalog. |
| KE-04 | Research hierarchy | implemented | Check repository first for identity; rank evidence by claim type, primary evidence, standards, scholarly/institutional sources, discovery aids, general web. Evidence: _schemas/source-and-citation-conventions.md; 09-research-and-sources/research-routing.md. Next: Track conflicting evidence and actual access. |
| KE-05 | External IDs and relations | partial | Preserve canonical IDs; index existing enrichment Wikidata QIDs and optional external IDs. Flag duplicate claims, never merge automatically. Evidence: _schemas/external-identifiers.md; tools/atlas-index. Next: Stable REL v1 and event pilot; migrate legacy rows in place, refine qualifiers and evidence. |
| KE-06 | Indexed lookup / token efficiency | partial | Extend existing SQLite/FTS5 prototype with bounded command-line lookup, evidence-backed relations, backlinks, source records and ID audit. Evidence: tools/atlas-index/query.py. Next: Bounded narrative discovery/coverage queries; benchmark actual retrieval and consider incremental index. |
| KE-07 | Focused curator skills | partial | Portable research routing and indexed lookup skills; scoped instructions for learning paths, people and elements; reuse five existing HoS skills. Evidence: AGENTS.md; .agents/skills/; scoped AGENTS.md. Next: Curriculum-design skill and standards added; expand scoped curator workflows and review learning outcomes. |
| KE-08 | Knowledge management guidelines | partial | Codify identity, source, chronology, geography, units, uncertainty, graph, freshness, copyright, security and regression policies. Evidence: developer-roadmap/standards.md. Next: Research/evidence, architecture, curriculum, progress and visualization standards; enforce claim/location gaps gradually. |
| KE-09 | Automated QA | partial | Existing GitHub Actions builds and tests SQLite; regression tests include lookup and external-ID behavior. Evidence: tools/atlas-index/tests; .github/workflows/atlas-index.yml. Next: REL/event/narrative validation, prerequisite cycle checks and health coverage; strengthen changed-only citation/link/geo checks. |
| KE-10 | Repository layout | implemented | Developer roadmap, research registry, scoped agent instructions and tools under existing structure, no folder migration. Evidence: README.md; developer-roadmap/. Next: Keep generated index ignored and content under numbered folders. |
| KE-11 | Skills, plugins and scripts | partial | Use skills for policy, scripts for deterministic operations, vetted APIs/plugins for external data, Actions for CI. Evidence: AGENTS.md; developer-roadmap/standards.md. Next: Review API terms, caching, rate limits and permissions; optional read-only MCP. |
| KE-12 | Science Atlas and phased delivery | partial | Roadmap and categorized resource explorer; static snapshot from approved commit. Evidence: Science Atlas; developer-roadmap/. Next: Knowledge health and narrative workshop, guidance and design docs; verify deployment separately, future incremental sync. |

## Phases

- **1 · Audit and standards** (implemented): Pin base and inspect the actual schema, tests, metadata and index; establish repository rules.
- **2 · Research infrastructure** (partial): Registry and human-guided routes available; API adapters, source caching and evidence freshness next.
- **3 · Knowledge database engine** (partial): Full SQLite rebuild, FTS5 and bounded queries exist; incremental maintenance and prerequisite extraction next.
- **4 · Automated QA** (partial): Existing CI plus regression tests; stronger changed-only validators and separate external checks next.
- **5 · Agent integration** (partial): Portable skills and scoped instructions; future vetted plugins and a read-only MCP server.
- **6 · Science Atlas integration** (partial): Static explorer and roadmap; keep publication separate. Future query graphs and unattended sync require design and authorization.

## Maintenance

Keep stable task IDs. Update statuses, acceptance evidence and unresolved gaps in roadmap.json and this readable view when implementing changes. Do not mark untested work complete. Resource registry entries are starting points, not automatically claim-level citations. The Atlas displays a read-only copy from an approved commit.

## Knowledge, narratives and curriculum — December 25, 2026

> Collect knowledge systematically. Connect it accurately. Tell it compellingly. Teach it progressively. Reinforce it through application.

Five layers: Canonical scientific knowledge → Evidence-backed relations and historical events → Narrative discovery and workshop → Reviewed curriculum and assessments → Portable Atlas experience. The Atlas remains a portable read-only prototype; GitHub Markdown remains canonical.

The [narrative workshop](../07-connections/narratives/README.md) introduces three provisional pilots: formation of periodic table, nature of light, from stone to metal. NAR IDs do not prescribe a final curriculum. A bounded graph search proposes sourced connections for editorial selection, not inferred influence.

### Reviewed implementation priorities

| Priority | Focus | Status | Acceptance / next work |
| --- | --- | --- | --- |
| 1 | Knowledge health | partial | Generated coverage indicators and queues; extend to claim evidence, prerequisites, name/place and remote freshness checks. |
| 2 | Relational architecture | partial | Stable REL pilot, historical event contract and narrative suggestions; expand evidence qualifiers and retrofit legacy edges in place. |
| 3 | Research and QA | partial | Research and intake standards, event/REL/prerequisite and narrative tests; expand citation, link, biography and location checks. |
| 4 | Retrieval | partial | Existing deterministic bounded index; benchmark performance and recall, then consider incremental/cached retrieval. |
| 5 | Release pipeline | partial | Pinned rebuild and CI; improve regression coverage and separate authorized sync; no scheduler yet. |
| 6 | Curriculum | partial | Provisional narrative workshops, learning design and original optics exercises; curate and test learning outcomes. |
| 7 | Visualization | partial | Model families, responsive rendering and validation standards; build tested lightweight pilots before advanced models. |
| 8 | Personalized learning | planned | Four provisional progress dimensions; private learner data, mastery and social experience require further workshop. |

### Development documentation

- [Knowledge architecture](knowledge-architecture/README.md)
- [Relational identifiers](knowledge-architecture/relational-identifiers.md)
- [Historical events](knowledge-architecture/historical-events.md)
- [Narrative discovery](knowledge-architecture/narrative-model.md)
- [Retrieval standards](knowledge-architecture/retrieval-standards.md)
- [Loose domain board](knowledge-architecture/domain-board.md)
- [Research guidelines](research-and-evidence/research-guidelines.md)
- [Claim-level provenance](research-and-evidence/claim-provenance.md)
- [Intake and validation](research-and-evidence/intake-and-validation.md)
- [Learning design](curriculum/learning-design.md)
- [Academic benchmarks](curriculum/academic-benchmarks.md)
- [Exercise standards](curriculum/exercise-standards.md)
- [Learner progress and retention](curriculum/mastery-and-retention.md)
- [Interactive models](visualization/interactive-models.md)
- [Rendering standards](visualization/rendering-standards.md)
- [Model validation](visualization/model-validation.md)
- [Knowledge health](quality/knowledge-health.md)
- [Automated checks](quality/automated-checks.md)
- [Atlas interface architecture](atlas-design/interface-architecture.md)
- [Design decisions](atlas-design/design-decisions.md)
- [Migration strategy](atlas-design/migration-strategy.md)

Progress means exploration, understanding, application and retention; design and data storage remain provisional. Visualization models and domain maps stay on the workshop roadmap until reviewed. No final curriculum, automatic historical assertions, learner profiles, unattended publishing or app migration is implied.
