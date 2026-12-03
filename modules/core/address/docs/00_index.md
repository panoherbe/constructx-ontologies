# Address Core Module Documentation

**Status:** Confirmed through domain review and implemented  
**Version:** 0.3.0  
**As of:** 1 December 2026\
**Scope:** `core/address`

## 1. Overview

A location assignment links a resource to an address, a geolocation, or both. Its role identifies the purpose, such as delivery or site access.

## 2. Introduction for Nontechnical Readers

> An address answers “Where?”. A LocationAssignment additionally answers “For whom?” and “For what purpose?”, such as use as a delivery address.

The easiest starting point is the [Conceptual Model](03_concept-model.md), followed by the [Concept Diagram](08_concept-diagram.md).

## 3. Documentation Package

| Document | Content |
| -------- | ------- |
| [Scope and Competency Questions](02_scope-and-competency-questions.md) | Domain scope and answerable questions |
| [Source Analysis](01_source-analysis.md) | Comparison of external address models |
| [Conceptual Model](03_concept-model.md) | Classes, relationships, and decisions |
| [Module Boundaries](04_module-boundaries.md) | Distinction from Contact, Agent, and Geo |
| [Term Catalog](05_term-catalog.md) | Concise reference of terms |
| [SHACL Requirements](06_shacl-requirements.md) | Domain-specific validation rules |
| [Core Shapes](07_core-shapes.md) | Executable data contract |
| [Concept Diagram](08_concept-diagram.md) | Visual summary |
| [Confluence Summary](09_confluence-overview.md) | German-language publication source for the concise module page |

## 4. Technical Artifacts

- T-Box: `../ontology/conx-addr.ttl`
- Core Shapes: `../shapes/conx-addr-core.shacl.ttl`
- HTML documentation: `address.html`

## 5. Examples and Tests

The example `../examples/rub-address.ttl` shows a complete address. Positive and negative validation examples are located in `../tests/`.

## 6. Additional Documents

- [Address Roles](10_address-roles.md)
- [Administrative Territories](11_administrative-territories.md)

Recipient instructions are defined by the optional Delivery Instructions (not included in the Core distribution) module, not by Address Core.

<a id="local-w3id-pilot"></a>

### Address identifiers and publication

The active module uses `https://w3id.org/constructx/address#`. For example,
`conx-addr:Address` identifies the same class in a contact's postal address and
in the [Bochum address example](../examples/rub-address.ttl). The namespace
also applies to the classes used by the country and administrative-area datasets.

| Resource | File |
| --- | --- |
| Address class definition | [HTML documentation](address.html#Address) |
| `https://w3id.org/constructx/address` | [Published Turtle filename](../ontology/ontology.ttl) · [Ontology source](../ontology/conx-addr.ttl) |
| `https://w3id.org/constructx/shapes/address/core` | [Published Turtle filename](../shapes/core.ttl) · [SHACL source](../shapes/conx-addr-core.shacl.ttl) |
| Assignment with an address and two roles | [Valid example](../tests/valid/complete-address.ttl) |
| Assignments missing a role or both location values | [Invalid example](../tests/invalid/assignment-missing-required-values.ttl) |

The module and shape graphs retain draft version `0.3.0` from the pilot.
To refresh this page's HTML class reference, configure
[OntoLens](../../../../docs/development/documentation-generation.md) and run
`uv run python -m scripts.prepare_address_pilot` from the repository root.
It writes `docs/address.html` inside the Address module and refreshes the
byte-identical publication copies `ontology/ontology.ttl` and `shapes/core.ttl`.

To check the active graph identifiers, the examples and the HTML download,
run `uv run pytest -q tests/test_address_w3id_pilot.py` from the repository root.

The [registered Address IRI](https://w3id.org/constructx/address) serves the
current graph. The [ontology snapshot](../versions/0.3.0/ontology.ttl) and
[shapes snapshot](../versions/0.3.0/shapes/core.ttl) preserve edition 0.3.0.
