# Register the Construct-X project and its Core module paths

Construct-X develops shared terms for exchanging construction data. This
submission requests `https://w3id.org/constructx/` for the project. Its first
module, Address, describes postal addresses and the roles they serve. The
same redirect patterns cover subsequent Core modules as they are published.

| Path under `/constructx/` | Representation | Intended GitHub Pages target |
| --- | --- | --- |
| Project root | HTML overview (302) | [Project overview](https://project-construct-x.github.io/constructx-ontologies/) |
| `address` | HTML by default (303) | [Address reference](https://project-construct-x.github.io/constructx-ontologies/modules/core/address/docs/address.html) |
| `address` | Explicit `Accept: text/turtle` (303) | [Address ontology](https://project-construct-x.github.io/constructx-ontologies/modules/core/address/ontology/ontology.ttl) |
| `shapes/address/core` | Turtle (303) | [Address Core shapes](https://project-construct-x.github.io/constructx-ontologies/modules/core/address/shapes/core.ttl) |

The Address redirect varies by `Accept`. In a browser the term IRI
`https://w3id.org/constructx/address#Address` leads to the class definition.
The draft covers the unversioned graphs. Versioned redirects will require
immutable release artifacts.

## Preparation and review

The rules map each module ID to `modules/core/{module}/docs/{module}.html`,
`modules/core/{module}/ontology/ontology.ttl` and `modules/core/{module}/shapes/core.ttl`.
The segments `alignment`, `catalog`, `docs`, `id`, `shapes` and `vocab` are
reserved. Routing matches the requested path. GitHub Pages serves whichever
files are present, including existing HTML for modules still awaiting migration.

From the repository root, run `uv run python -m scripts.prepare_w3id_redirects`
to prepare the Turtle files for all migrated Core modules. Run the same command
with `--check` to verify that each public copy matches its manifest source
byte for byte. Future modules use the original registration. Publish their
files and verify their public URLs when ready.

After review, transfer the Address changes to the public repository and switch
the Pages publishing source to `main` and `/ (root)`. Before submitting to
w3id, open the project overview and the Address class anchor, check that both
Turtle targets above return HTTP 200 with `Content-Type: text/turtle`, and
parse the responses to verify the ontology and shape graph IRIs.

## Maintainer

Sven Zentgraf · [@TC131425](https://github.com/TC131425) · [sven.zentgraf@rub.de](mailto:sven.zentgraf@rub.de)
