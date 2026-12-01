# Register /constructx/ for the Construct-X Core Ontologies

## Brief description

We request `https://w3id.org/constructx/` as the persistent namespace for
the Construct-X Core Ontologies. These ontologies define shared terms for
exchanging construction data. Address is the first module to use the namespace.
For example, `https://w3id.org/constructx/address#Address` identifies the class
for a postal address.

The proposed rules redirect the project root to our overview on GitHub Pages.
For a module IRI, browsers receive the HTML reference by default and clients
requesting `text/turtle` receive the RDF ontology. Each Core SHACL graph has
its own IRI. The same rules cover future Core modules as they are published.

| Requested path under `/constructx/` | HTTP response | Target |
| --- | --- | --- |
| Project root | 302 | [Project overview](https://project-construct-x.github.io/constructx-ontologies/) |
| `address` | 303, HTML by default | [Address reference](https://project-construct-x.github.io/constructx-ontologies/modules/core/address/docs/address.html) |
| `address` with `Accept: text/turtle` | 303 | [Address ontology](https://project-construct-x.github.io/constructx-ontologies/modules/core/address/ontology/ontology.ttl) |
| `shapes/address/core` | 303 | [Address Core shapes](https://project-construct-x.github.io/constructx-ontologies/modules/core/address/shapes/core.ttl) |

We tested the redirect rules with Apache. All four public targets returned
HTTP 200. The HTML reference contains the `#Address` anchor, and both RDF
files were served as `text/turtle`.

## Maintainer

Sven Zentgraf · [@TC131425](https://github.com/TC131425) · [sven.zentgraf@rub.de](mailto:sven.zentgraf@rub.de)
