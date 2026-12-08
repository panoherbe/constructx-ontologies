# constructx: resolve versions, reference data and named shapes

The Construct-X Core Ontologies use the namespace registered in [PR #7361](https://github.com/perma-id/w3id.org/pull/7361). This proposal extends the existing rules to publish versioned Core graphs, named shape sets, Core reference vocabularies and revision-specific object descriptions from GitHub Pages.

All the examples below return a 303 redirect to Turtle. The existing project homepage and HTML/Turtle negotiation for ontology IRIs keep their original targets.

| Path under `/constructx/` | GitHub Pages target |
| --- | --- |
| `contact/0.3.1` | [Contact ontology](https://project-construct-x.github.io/constructx-ontologies/modules/core/contact/versions/0.3.1/ontology.ttl) |
| `shapes/vso/isoprops/0.2.0` | [ISOProps validation profile](https://project-construct-x.github.io/constructx-ontologies/modules/core/vso/versions/0.2.0/shapes/isoprops.ttl) |
| `vocab/contact-channel` | [Current contact channels](https://project-construct-x.github.io/constructx-ontologies/datasets/reference/vocabularies/contact-channel/contact-channel.ttl) |
| `vocab/administrative-area/nuts-2/0.3.0` | [NUTS 2 edition](https://project-construct-x.github.io/constructx-ontologies/datasets/reference/administrative-territories/nuts-2/versions/w3id/0.3.0.ttl) |
| `id/organization/ecbe8336-94ab-5c11-8220-94f260963eb2/revision/1` | [Publisher revision](https://project-construct-x.github.io/constructx-ontologies/datasets/reference/objects/organization/ecbe8336-94ab-5c11-8220-94f260963eb2/revision/1.ttl) |

Vocabulary terms share their vocabulary's hash namespace. A versioned vocabulary request selects an edition published under w3id. Reference objects use a stable GUID and a separate numbered revision.

Maintainer: Sven Zentgraf · [@TC131425](https://github.com/TC131425) · [sven.zentgraf@rub.de](mailto:sven.zentgraf@rub.de)
