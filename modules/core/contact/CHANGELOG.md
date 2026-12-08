# Changelog

## Ontology 0.3.1 and Core shapes 0.5.0 - 2026-12-08

The publisher uses a revision-specific w3id identifier. Validation uses the w3id reference vocabulary IRIs.

## Ontology 0.3.0 and Core shapes 0.4.0 - 2026-12-07

[Ontology 0.3.0](versions/0.3.0/ontology.ttl) and [Core shapes 0.4.0](versions/0.4.0/shapes/core.ttl).

Use the new predicate IRIs in Turtle data, SPARQL queries and SHACL paths. Each relationship keeps its direction and meaning.

| Previous name | New name |
| --- | --- |
| `conx-contact:contactChannel` | `conx-contact:usesContactChannel` |
| `conx-contact:contactPlatform` | `conx-contact:usesContactPlatform` |
| `conx-contact:contactPurpose` | `conx-contact:hasContactPurpose` |
| `conx-contact:contactUsage` | `conx-contact:hasContactUsage` |
| `conx-contact:contactURI` | `conx-contact:hasContactURI` |


## Unreleased

- Adopt `https://w3id.org/constructx/contact#` for Contact terms and
  `https://w3id.org/constructx/shapes/contact/core#` for Core shapes.
  The ontology retains draft version `0.2.0` and the shapes retain `0.3.0`.

## Core Shapes 0.3.0 - 2026-11-26

- Postal contact methods validate `hasAssignedAddress` on the referenced assignment. The contact T-Box remains at 0.2.0.

## 0.2.0 - 2026-11-19

- Postal methods now use `usesLocationAssignment`. The referenced assignment must contain exactly one typed `Address`.

## Unreleased - 2026-09-03

- Added `docs/09_confluence-overview.md` as the sole publication source for the concise Confluence module page.
- Standardized the documentation package and added accessible examples.

## 0.1.0 - 2026-08-27

- Added the initial Contact T-Box for contact points, contact methods, channels, usage contexts, purposes, and platforms.
- Defined postal contact methods through `usesAddressAssignment -> conx-addr:AddressAssignment`.
- Modeled `hasContactPoint` without a strict RDFS domain.
