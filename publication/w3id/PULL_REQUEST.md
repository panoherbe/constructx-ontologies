# constructx: resolve versioned Core ontology and shape IRIs

The Construct-X Core Ontologies use version IRIs in `owl:imports` so that
validators can load the exact edition of a graph. This extends the namespace
registered in [PR #7361](https://github.com/perma-id/w3id.org/pull/7361).

The two new rules return HTTP 303 to a version-specific Turtle file on GitHub
Pages. The ontology and its Core SHACL graph each have their own version.
For example, the Contact ontology is at version 0.2.0 and its shapes are at 0.3.0.

| IRI | Turtle target |
| --- | --- |
| `https://w3id.org/constructx/contact/0.2.0` | [Contact ontology 0.2.0](https://project-construct-x.github.io/constructx-ontologies/modules/core/contact/versions/0.2.0/ontology.ttl) |
| `https://w3id.org/constructx/shapes/contact/core/0.3.0` | [Contact Core shapes 0.3.0](https://project-construct-x.github.io/constructx-ontologies/modules/core/contact/versions/0.3.0/shapes/core.ttl) |

Each new graph version gets its own file. The same rules serve future numeric
versions and Core modules under these paths. The original module IRIs continue
to serve HTML or Turtle according to the request's `Accept` header.

Maintainer: Sven Zentgraf · [@TC131425](https://github.com/TC131425) · [sven.zentgraf@rub.de](mailto:sven.zentgraf@rub.de)
