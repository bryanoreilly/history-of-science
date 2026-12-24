# Chemical compounds and mixtures

The record types are additive: existing elements, technologies, concepts and learning-path IDs are unchanged. Allocate sequential four-digit CMP or MIX IDs only after inspecting the complete ID inventory. Resolve aliases and verified external identifiers; do not equate isomers, salts, hydrates or variable commercial materials.

## Compound

Store at `12-chemistry-and-elements/compounds/<name>.md`; type `compound`. Require id, name, status, formula (plain ASCII molecular formula or formula unit), structure (human-readable connectivity or structural description), and nonempty unique `element_ids` resolving to canonical element records. Optional `structure_kind` distinguishes network solid, ionic lattice or crystal formula unit from discrete molecular structures. Optional `smiles`, aliases and verified external_ids (CAS/PubChem). Do not force a molecular representation onto network solids or ionic formula units. Report measured properties with units, conditions, source and uncertainty. Include history, applications, hazards, and source-backed diagrams; no hazardous formulation or handling instructions.

## Mixture

Store at `12-chemistry-and-elements/mixtures/<name>.md`; type `mixture`. Require id, name, status, composition_kind (plain-language classification), and components (list of known canonical component IDs and roles). Empty list is permitted for a heterogeneous composition without a verified fixed roster, e.g. gasoline. Each component ID must resolve to an element, compound, or different mixture. No composition cycles. Optional numeric minimum, maximum or nominal must use an explicit basis (volume_percent, mass_percent, mole_percent) and be between 0 and 100. Distinguish ranges, upper bounds and nominal labels. Never assign a molecular formula or SMILES to a mixture. Do not infer unspecified proportions or provide unsafe formulation instructions.

## Relations and presentation

Use ordinary relative links and existing `includes` typed relationships when evidenced; membership denotes constituent identity, not pure elemental phase. Chemical metadata is validated and indexed with existing canonical records; explicit typed graph edges carry evidence and citations. Technology records document engineering/historical applications and remain separate from material identity. Formulas and aliases support lookup. Source-backed original structure diagrams show connectivity (not geometry unless stated); conceptual mixture visuals identify basis and variation, never imply a fixed recipe. Maintain sources and place records under existing conventions.

Templates: [compound](../_templates/compound.md) · [mixture](../_templates/mixture.md).
