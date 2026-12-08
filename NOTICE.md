# Notices

This content is produced in the scope of the _Construct-X_ project, funded by the German Federal Ministry for Economic Affairs and Energy (BMWE) under the funding number 13IPC038F.

## Licenses
Construct-X licenses its own code under [Apache-2.0](LICENSE) and its own
ontologies, documentation and other non-code content under [CC BY 4.0](LICENSE_non-code).

## Third-Party Content
Third-party material is distributed under its applicable license.

### Code of Conduct
The `CODE_OF_CONDUCT.md` is adapted from the Contributor Covenant, version 3.0, permanently available at [https://www.contributor-covenant.org/version/3/0/](https://www.contributor-covenant.org/version/3/0/). Contributor Covenant is stewarded by the Organization for Ethical Source and licensed under CC BY-SA 4.0. To view a copy of this license, visit [https://creativecommons.org/licenses/by-sa/4.0/](https://creativecommons.org/licenses/by-sa/4.0/).

### Ontologies and Reference Data

The Core ontologies reference established external vocabularies including
ADMS, DCAT, Dublin Core, FOAF, OPM, QUDT, Schema.org, SKOS, vCard RDF and W3C
ORG. These external ontologies are referenced by IRI and are not redistributed
as part of this repository. The supporting VSO/ISOProps profile also references ISOProps by IRI.

The ISO 3166 reference datasets use data extracted from EU Vocabularies. Their
source, extraction version and license are documented in the corresponding
`dataset.yaml` and `README.md` files. Every included Construct-X module and
reference dataset records its source and license in its local metadata.

### NUTS 2 regions

The [NUTS 2 vocabulary](datasets/reference/administrative-territories/nuts-2/data/nuts-2-regions.ttl)
is distributed under EPL-2.0. Its region codes and names come from the Gaia-X
Service Characteristics `NUTS2Region` enumeration, release `v2.3.0`.
Construct-X represents them as RDF resources with typed identifiers and country links.
The [dataset documentation](datasets/reference/administrative-territories/nuts-2/README.md#license-and-attribution)
identifies the exact source and accompanies the data in the release alongside the
[full EPL-2.0 license text](datasets/reference/administrative-territories/nuts-2/LICENSE-EPL-2.0.txt).
The [published term list and Turtle editions](datasets/published/administrative-area/nuts-2/index.html) carry the same dataset attribution.
