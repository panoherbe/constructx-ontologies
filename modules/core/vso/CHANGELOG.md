# Changelog

## Ontology 0.1.1 and Core shapes 0.1.1 - 2026-12-08

The publisher uses a revision-specific w3id identifier. The ISOProps profile 0.2.0 verifies GUIDs and revisions under the new property identifier path.

## Namespace migration · 4 December 2026

- Publish [ontology 0.1.0](versions/0.1.0/ontology.ttl) and [Core shapes 0.1.0](versions/0.1.0/shapes/core.ttl) under `https://w3id.org/constructx/vso`.

## Unreleased

- 2026-11-03: Aligned the concise Confluence summary and its index entry with
  the shared Core module documentation pattern. Supplementary analysis and
  review documents remain available through the documentation index.
- 2026-11-03: Translated the VSO Confluence publication source into German;
  all detailed repository documentation remains in English.

- 2026-10-06: PropertyStateShape now selects only VSO states and VSO links,
  rather than arbitrary resources with `schema:value`. Quantities can therefore
  be validated alongside property states.

- Added `docs/09_confluence-overview.md` as the sole publication source for the concise Confluence module page.
- Migrated the documentation package to the shared Core structure and added accessible examples.
- Added and integrated the VSO 0.1.0 ontology.
- Confirmed the OPM subclass and subproperty alignments.
- Retained `schema:value` as the single value predicate.
- Changed every assignment to exactly one property state.
- Changed the used-unit cardinality from exactly one to optional, at most one.
- Added versioned VSO Core Shapes with stable validation codes.
- Added valid examples, focused invalid fixtures and automated tests.
- Reserved ISOProps-specific constraints for a separate profile or alignment.
