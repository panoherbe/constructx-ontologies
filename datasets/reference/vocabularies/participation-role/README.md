# Construct-X Participation Roles

Current graph: `https://w3id.org/constructx/vocab/participation-role`. [Turtle 0.3.0](versions/w3id/0.3.0.ttl) · [Previous publication 0.2.1](versions/0.2.1.ttl).

Controlled reference vocabulary for general roles of agents in
`conx-part:Participation`.

## Version 0.3.0

Included values:

- `part-role:CommissioningPartyRole`
- `part-role:ContractorRole`
- `part-role:SupplierRole`
- `part-role:ArchitectRole`
- `part-role:EngineerRole`

Each value is both a `conx-part:Role` and a `skos:Concept`. Architect and
Engineer describe a function in the respective context; they do not classify
the agent by profession or organization type.

Domain-specific roles are derived during development of the responsible
domain module and maintained in separate SKOS Concept Schemes. This minimal
vocabulary is neither a universal nor a closed list of roles.

## Migrating existing assignments

Use `part-role:CommissioningPartyRole` for the agent commissioning the work.
Version 0.2.0 retains `part-role:ClientRole` as a deprecated term with a
`dcterms:isReplacedBy` link. Consumers pinned to [version 0.1.0](versions/0.1.0.ttl)
can continue to load that graph.

The [0.2.0 graph](versions/0.2.0.ttl) uses the earlier Participation class IRI.
