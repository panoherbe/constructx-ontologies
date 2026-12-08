# Core Reference Datasets

Reference data is maintained separately from ontology T-Boxes and SHACL shapes.
This distribution includes the vocabularies and administrative datasets used
or documented by the Core modules.

- [Construct-X ISO 3166-1 Countries](reference/administrative-territories/iso-3166-1-countries/README.md) — 0.2.0
- [Construct-X German States according to ISO 3166-2](reference/administrative-territories/iso-3166-2-de/README.md) — 0.3.0
- [Construct-X NUTS 2 Regions](reference/administrative-territories/nuts-2/README.md) — 0.3.0
- [Construct-X Address Roles](reference/vocabularies/address-roles/README.md) — 0.4.0
- [Construct-X Contact Channels](reference/vocabularies/contact-channel/README.md) — 0.2.0
- [Construct-X Contact Platforms](reference/vocabularies/contact-platform/README.md) — 0.2.0
- [Construct-X Contact Purposes](reference/vocabularies/contact-purpose/README.md) — 0.2.0
- [Construct-X Contact Usage](reference/vocabularies/contact-usage/README.md) — 0.2.0
- [Construct-X Contract Types](reference/vocabularies/contract-type/README.md) — 0.2.0
- [Construct-X Document Statuses](reference/vocabularies/document-status/README.md) — 0.2.0
- [Construct-X Document Types](reference/vocabularies/document-type/README.md) — 0.2.0
- [Construct-X Gender](reference/vocabularies/gender/README.md) — 0.2.0
- [Construct-X Human Sex](reference/vocabularies/human-sex/README.md) — 0.2.0
- [Construct-X Identifier Scheme Datatypes](reference/vocabularies/identifier-scheme/README.md) — 0.4.0
- [Construct-X Participation Roles](reference/vocabularies/participation-role/README.md) — 0.3.0
- [Construct-X Status kinds](reference/vocabularies/status-kind/README.md) — 0.2.0
- [Construct-X Status reasons](reference/vocabularies/status-reason/README.md) — 0.2.0
- [Construct-X Status values](reference/vocabularies/status-value/README.md) — 0.2.0

For example, Address can reference the country concept for Germany; its
identifier uses an ISO 3166 datatype from the shared identifier-scheme
vocabulary. NUTS 2 is an optional administrative reference vocabulary described
by Address, not a mandatory field on every address. Status uses separate
vocabularies for status kind, value and reason.

Each dataset records its version, source and license in `dataset.yaml`.
Intentional multilingual labels and source data are preserved.

## Publisher and property references

All Core graphs identify their publisher with the same [organization revision](reference/objects/organization/ecbe8336-94ab-5c11-8220-94f260963eb2/revision/1.ttl). A revision-specific IRI retains its GUID and revision number when cited from another graph.

The VSO examples use two illustrative property identifiers for [wall height](reference/objects/property/550e8400-e29b-41d4-a716-446655440000/current.ttl) and [fire resistance](reference/objects/property/67c8f11c-8804-4ab5-843d-c365f36f6c68/current.ttl). Their first revisions document the references made by the VSO examples. [Wall height revision 2](reference/objects/property/550e8400-e29b-41d4-a716-446655440000/revision/2.ttl) also contains the ISOProps definition used in the measured-property example, including the REAL datatype and metre as the permitted unit. External property dictionaries use the identifiers issued by their owners.

## Updating an existing graph

Replace the former project base `https://www.construct-x.org/` with `https://w3id.org/constructx/` on the migrated Core `vocab/` and `id/` resources. Keep each term's exact suffix and each object's GUID and revision. For example, an email method references `https://w3id.org/constructx/vocab/contact-channel#email`. Apply the same change to datatype IRIs on identifiers, cached graphs and SPARQL queries. Load matching editions of the ontology, validation shapes and reference data together.

The Pages publication command derives the public path from each vocabulary IRI. The [country term list](published/country/index.html#DEU) and its [current Turtle graph](published/country/data.ttl) illustrate the two representations. The [versioning guide](../docs/architecture/versioning.md#2-referenzvokabulare) explains the layout for additional datasets and editions.

The current data file and the exact w3id edition in `versions/w3id/` contain the same Turtle bytes. The preceding editions in `versions/` retain the original graph and term identifiers. The [versioning guide](../docs/architecture/versioning.md) explains how to prepare a new edition.
