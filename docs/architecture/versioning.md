<a id="versionierung"></a>

# Versioning

Each ontology module and reference-data artifact is versioned in a traceable way. Construct-X distinguishes three models.

<a id="1-ontologien-und-shacl-graphen"></a>

## 1. Ontologies and SHACL Graphs

Ontologies and SHACL graphs are versioned as complete graphs using SemVer.

Rules:

- The stable graph IRI remains unchanged.
- Each publication receives a SemVer version IRI.
- Term IRIs do not contain a version number.
- Published versions are immutable.
- The unversioned graph IRI points to the current recommended version.
- Older versions remain accessible through their version IRIs.
- Removed IRIs must never be reused for other terms.

SHACL graphs are organized into named shape sets for each module. This allows
general Core rules and later application profiles to be versioned
independently:

```text
Stable Core shape graph: https://w3id.org/constructx/shapes/address/core
Core shape version:      https://w3id.org/constructx/shapes/address/core/0.3.0
Shape namespace:         https://w3id.org/constructx/shapes/address/core#
```

Address Ontology example:

```text
Ontology IRI: https://w3id.org/constructx/address
Version IRI:  https://w3id.org/constructx/address/0.3.0
Namespace:    https://w3id.org/constructx/address#
```

### Publishing an exact version

For each Core graph under `https://w3id.org/constructx/`, the Pages publisher
uses the corresponding version from `module.yaml`. Contact has two such graphs.

| Version requested | File inside `modules/core/contact/` |
| --- | --- |
| `contact/0.2.0` | [versions/0.2.0/ontology.ttl](../../modules/core/contact/versions/0.2.0/ontology.ttl) |
| `shapes/contact/core/0.3.0` | [versions/0.3.0/shapes/core.ttl](../../modules/core/contact/versions/0.3.0/shapes/core.ttl) |

Run `uv run python -m scripts.prepare_w3id_redirects` to prepare the files.
The publisher checks the RDF version declarations, copies the canonical Turtle
bytes and refuses to replace an existing snapshot with different content.
When a graph changes, assign a new version to that graph in the manifest and
RDF. Update consumers that should use the new edition. Earlier snapshot files
stay in Git and on Pages. During review, changes under existing version paths
should consist only of new files.

For example, the Person shapes 0.1.1 and Organization shapes 0.3.1 import the w3id edition of the
[Identifier shapes 0.1.0](../../modules/core/identifier/versions/0.1.0/shapes/core.ttl). The earlier Person 0.1.0 and Organization 0.3.0 shape files preserve their original import IRI.

VSO also publishes its [ISOProps profile](../../modules/core/vso/shapes/isoprops.ttl) and the [0.2.0 snapshot](../../modules/core/vso/versions/0.2.0/shapes/isoprops.ttl). The local redirect proposal covers both named shape sets. The relative Pages links point directly to the files.

Before submitting the [version redirect proposal](../../publication/w3id/PULL_REQUEST.md),
publish these files to Pages and check that the target URLs serve Turtle.
After the extension is deployed at w3id, a version IRI will redirect to its
snapshot independently of the current edition.

<a id="2-referenzvokabulare"></a>

## 2. Reference Vocabularies

Reference vocabularies are also versioned as complete graphs using SemVer.

Rules:

- The stable vocabulary IRI remains unchanged.
- Each publication receives a SemVer version IRI.
- Vocabulary terms do not contain a version number.
- Published versions are immutable.
- Wherever possible, terms are deprecated rather than deleted.

Example:

```text
Vocabulary:         https://w3id.org/constructx/vocab/wall-type
Vocabulary version: https://w3id.org/constructx/vocab/wall-type/1.2.0
Term:               https://w3id.org/constructx/vocab/wall-type#ExternalWall
```

The stable vocabulary IRI has two representations. A browser opens the HTML term list. A client requesting `text/turtle` receives the current graph. A fragment such as `country#DEU` identifies the same term in both. Version IRIs always select an immutable Turtle edition.

The publication command derives the path after `/vocab/` from `dataset.yaml`, including nested paths. Under `datasets/published/{path}/` it prepares `index.html`, `data.ttl`, and `versions/{semver}.ttl`. The Turtle files reproduce the canonical data and the w3id editions in the source dataset’s `versions/w3id/` directory. Earlier editions under the former authority stay in its `versions/` directory. New vocabulary paths and versions follow the same redirect rules.

Run `uv run python -m scripts.prepare_w3id_redirects` after updating the version in the manifest and in the RDF. Include the new snapshot in `artifacts.release_files` to ship it with the release package. The same command with `--check` verifies that the current data and its published edition match.

<a id="3-referenzobjekte"></a>

## 3. Reference Objects

Reference objects under `/id/` are versioned individually and do not use SemVer.

Rules:

- A conceptual version of an object has a GUID.
- A revision retains the GUID and increments the revision number.
- A new conceptual version of an object receives a new GUID.
- Published revisions are immutable.
- Normative and reproducible references use the GUID and revision number.

Example:

```text
Current revision:
https://w3id.org/constructx/id/property/550e8400-e29b-41d4-a716-446655440000

Exact revision:
https://w3id.org/constructx/id/property/550e8400-e29b-41d4-a716-446655440000/revision/2
```

The SemVer version of a published graph and the revision of a reference object described within it are independent pieces of information.

The detailed rules are defined in `docs/architecture/construct-x-namespace-konzept.md`.
