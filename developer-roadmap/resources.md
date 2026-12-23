# Research and agent-tool resource map

Starting points, not evidence that a claim has been verified. External software is a candidate only; check current docs, provenance, license, permission and code before use. No software from this directory is installed automatically.

## Scientific research sources

### Chemistry & materials

- [IUPAC](https://iupac.org/): Terminology and nomenclature standards.
- [CIAAW](https://ciaaw.org/): Standard atomic weights and isotopic abundances.
- [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/): Thermochemical and spectroscopy measurements; check units and conditions.
- [PubChem](https://pubchem.ncbi.nlm.nih.gov/): Element and chemical substance identity; inspect contributing sources.
- [Royal Society of Chemistry](https://periodic-table.rsc.org/): Element profiles, applications and history.
- [Materials Project](https://materialsproject.org/): Computed materials and crystalline structures; distinguish calculations from measurements.
- [Crystallography Open Database](https://www.crystallography.net/cod/): Crystallographic records and original references.
- [USGS mineral information](https://www.usgs.gov/centers/national-minerals-information-center): Extraction, resources and production.

### History, biography & geography

- [Wikidata](https://www.wikidata.org/): Entity resolution, QIDs, sourced claims and date precision.
- [Wikipedia](https://en.wikipedia.org/): Orientation, aliases and bibliography discovery; not final authority.
- [Nobel Prize](https://www.nobelprize.org/): Prize records, original lectures and biographies.
- [Science History Institute](https://www.sciencehistory.org/): Chemistry history, biographies, artifacts and collections.
- [MacTutor](https://mathshistory.st-andrews.ac.uk/): Mathematics biographies and histories.
- [Smithsonian](https://www.si.edu/): Historical artifacts and museum collections.
- [GeoNames](https://www.geonames.org/): Place identities and locality coordinates; not historical association evidence.
- [Google Patents](https://patents.google.com/): Patent discovery; verify priority and status with original document.

### Academic literature

- [Crossref](https://www.crossref.org/): DOI and publication metadata verification, not verification of the paper’s claims.
- [OpenAlex](https://openalex.org/): Discover papers, citation networks and researcher identifiers.
- [Semantic Scholar](https://www.semanticscholar.org/): Related papers and citation discovery.
- [arXiv](https://arxiv.org/): Physics, mathematics and engineering preprints.
- [ChemRxiv](https://chemrxiv.org/): Chemistry preprints; mark peer review status.
- [Europe PMC](https://europepmc.org/): Life science literature and accessible full text.
- [OSTI](https://www.osti.gov/): Energy, physics and government research.

### Learning media

- [Theodore Gray companion](https://periodictable.com/): Specimen photographs, element examples and context; check image rights.
- [YouTube](https://www.youtube.com/): Original creator metadata, captions and episode locator.
- [Crash Course](https://thecrashcourse.com/): Course identity and official learning content.
- [Veritasium](https://www.veritasium.com/): Creator notes, video metadata and associated references.
- [WorldCat](https://search.worldcat.org/): Book editions and bibliographic identity; not access to full text.

## GitHub repositories worth exploring

### Scientific and research skills

- [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills): Evaluate individual chemistry, literature and data-source skills.
- [Research Agent Skills](https://github.com/KalarisLabs/research-agent-skills): Evaluate citation verification and literature workflows.

### Agent ecosystem

- [OpenAI Skills (archived guidance)](https://github.com/openai/skills): Legacy reference; README directs users to current plugin examples.
- [Anthropic Skills](https://github.com/anthropics/skills): Portable skill patterns.
- [MCP example servers](https://github.com/modelcontextprotocol/servers): Tool server patterns; do not install or grant permissions blindly.
- [AgentMem (candidate)](https://github.com/philpoore/agentmem): Previously suggested candidate; availability and suitability not verified.

### Data quality and search

- [LinkML](https://github.com/linkml/linkml): Machine-readable schema modeling.
- [ripgrep](https://github.com/BurntSushi/ripgrep): Fast fallback text lookup.
- [Datasette](https://github.com/simonw/datasette): Read-only SQLite exploration.
- [Lychee](https://github.com/lycheeverse/lychee): External link checking, preferably non-blocking.

## Learning-path research routes

### Element properties / Gray’s The Elements

Sources in suggested order: CIAAW, IUPAC, NIST Chemistry WebBook, PubChem, Royal Society of Chemistry, Theodore Gray companion, USGS mineral information, Materials Project.
Query: `<element name or symbol> <property> <temperature pressure phase> ; <element> discovery isolation applications`.
Verify atomic number and conditions; identify isotope versus standard atomic weight; verify image licensing.

### The Disappearing Spoon / chemistry history

Sources in suggested order: WorldCat, Royal Society of Chemistry, Science History Institute, Nobel Prize, Wikidata, Crossref, OpenAlex.
Query: `<author> <book> <edition> <chapter topic>; <scientist> <discovery> <year> original publication`.
Use recollection as prompts, not book text. Trace claims and locations to stronger evidence; mark actual chapter coverage.

### Veritasium / Crash Course / YouTube

Sources in suggested order: YouTube, Veritasium, Crash Course, Crossref, OpenAlex, NIST Chemistry WebBook, arXiv, OSTI.
Query: `<exact case-sensitive video ID> <title> transcript captions; <experiment or concept> original paper`.
Creator captions first; alternate transcript with provider, URL, timestamps and coverage; if unavailable, metadata-only stub. Select domain sources based on topic.

### Biographies and places

Sources in suggested order: Wikidata, Wikipedia, Nobel Prize, Science History Institute, MacTutor, Smithsonian, GeoNames.
Query: `<full name alias> <field> <institution> ; <person> <event> <historic site>`.
Resolve identity and QID; inspect dates/calendars and cited exchanges; verify historic association separately from coordinates. Use Commons file license and attribution.

### New research / weekly briefing

Sources in suggested order: Crossref, OpenAlex, Semantic Scholar, ChemRxiv, arXiv, Europe PMC, OSTI, Materials Project.
Query: `<element/material> <property/application> recent primary publication DOI`.
Check publication date, access, review status and limitations; trace historical precursors and prerequisites. Do not import unreviewed findings automatically.

### Inventions and engineering

Sources in suggested order: Google Patents, Smithsonian, OSTI, Crossref, OpenAlex, NIST Chemistry WebBook.
Query: `<technology> <inventor> <year> patent original technical report`.
Separate invention, patent, demonstration and commercialization; verify the materials, mechanism and historical location.
