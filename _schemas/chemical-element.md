# Chemical Element Records

Place canonical records at `12-chemistry-and-elements/elements/<element-name>.md`.
Use lowercase, hyphenated English filenames and one record per atomic number.
Register each new record in the [element index](../12-chemistry-and-elements/README.md).

| YAML field | Rule |
| --- | --- |
| `id` | Stable string: `ELM-` plus four-digit, zero-padded atomic number (e.g. `ELM-0018`). |
| `type` | Literal `element`. |
| `name` | Nonempty English element name. |
| `symbol` | Case-sensitive IUPAC symbol. |
| `atomic_number` | Positive integer; must match the ID. |
| `status` | Repository status: `stub`, `developing`, `reviewed`, or `well-sourced`. |
| `group` | Optional integer 1–18; omit if unassigned. |
| `period` | Optional integer 1–7. |
| `classification` | Optional string, such as `noble gas`. |
| `discovery_year` | Optional integer for an established year; use prose for disputed or ancient dates. |

Keep scientific values with units, conditions, uncertainty, and sources in
the body. In particular, distinguish an isotope's mass, a sample's atomic
weight, and the standard atomic weight. Separate **formation** (what produces
the atoms), **occurrence** (where they are found), and **recovery** (how humans
obtain the element). If a heading does not apply or evidence is lacking,
say so rather than supplying a speculative value.

Use repository-relative links and the [connection vocabulary](connection-vocabulary.md)
for links to canonical records. See the [template](../_templates/element.md)
and [Argon example](../12-chemistry-and-elements/elements/argon.md).
