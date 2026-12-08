# constructx: resolve versions, reference data and named shapes

The Construct-X Core Ontologies use the namespace registered in [PR #7361](https://github.com/perma-id/w3id.org/pull/7361). This proposal extends the existing rules to publish versioned Core graphs, named shape sets, Core reference vocabularies and revision-specific object descriptions from GitHub Pages.

The proposed rules send browsers to HTML for current vocabularies and serve Turtle when requested with `Accept: text/turtle`. A country link ending in `#DEU` leads to Germany’s entry in either representation. Requests for exact graph editions, named shapes and object revisions redirect to Turtle.

| Path under `/constructx/` | GitHub Pages target |
| --- | --- |
| `contact/0.3.1` | [Contact ontology](https://project-construct-x.github.io/constructx-ontologies/modules/core/contact/versions/0.3.1/ontology.ttl) |
| `shapes/vso/isoprops/0.2.0` | [ISOProps validation profile](https://project-construct-x.github.io/constructx-ontologies/modules/core/vso/versions/0.2.0/shapes/isoprops.ttl) |
| `vocab/country#DEU` in a browser | [Germany in the HTML term list](https://project-construct-x.github.io/constructx-ontologies/datasets/published/country/index.html#DEU) |
| `vocab/country` with `Accept: text/turtle` | [Current country graph](https://project-construct-x.github.io/constructx-ontologies/datasets/published/country/data.ttl) |
| `vocab/administrative-area/nuts-2/0.3.0` | [NUTS 2 edition](https://project-construct-x.github.io/constructx-ontologies/datasets/published/administrative-area/nuts-2/versions/0.3.0.ttl) |
| `id/organization/ecbe8336-94ab-5c11-8220-94f260963eb2/revision/1` | [Publisher revision](https://project-construct-x.github.io/constructx-ontologies/datasets/reference/objects/organization/ecbe8336-94ab-5c11-8220-94f260963eb2/revision/1.ttl) |

The same rules accept new module names, nested vocabulary paths, exact editions and object types. The project generates the Pages targets from its dataset manifests. Reference objects use a stable GUID and a separate numbered revision.

Maintainer: Sven Zentgraf · [@TC131425](https://github.com/TC131425) · [sven.zentgraf@rub.de](mailto:sven.zentgraf@rub.de)
