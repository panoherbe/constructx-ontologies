# Construct-X Core Ontologies

This repository provides the reusable Core ontologies of Construct-X, their
documentation, examples, SHACL validation rules and reference data.

**Status:** Draft. Each module is versioned independently.

## Address and the project namespace

The project namespace is `https://w3id.org/constructx/`.
All Core modules use this base. For example, a postal
address has the class IRI `https://w3id.org/constructx/address#Address`.
Read the [Address class definition](modules/core/address/docs/address.html#Address),
download the [Turtle ontology](modules/core/address/ontology/ontology.ttl), or
inspect the [Core validation rules](modules/core/address/shapes/core.ttl).
[Agent](modules/core/agent/docs/agent.html#Agent),
[Contact](modules/core/contact/docs/contact.html#ContactPoint),
[Person](modules/core/person/docs/person.html#Person),
[Organization](modules/core/organization/docs/organization.html#Organization),
[Georeferencing](modules/core/georeferencing/docs/georeferencing.html#GeoReferencing),
[Identifier](modules/core/identifier/docs/identifier.html#metadata),
[Document](modules/core/document/docs/document.html#Document),
[VSO](modules/core/vso/docs/vso.html#AssignedProperty),
[Status](modules/core/status/docs/status.html#StatusAssignment),
[Participation](modules/core/participation/docs/participation.html#Participation) and
[Contract](modules/core/contract/docs/contract.html#Contract) also use this base.
The [registered namespace](https://w3id.org/constructx/) serves the current Core
graphs as their files are published on GitHub Pages. The proposed extension for
exact graph versions, reference data and revision-specific object descriptions is described in the [versioning guide](docs/architecture/versioning.md).

## Core Modules

| Module | Version | Purpose |
| --- | --- | --- |
| [Address](modules/core/address/README.md) | 0.3.1 | Structured addresses and location assignments with an address, a geographic reference, or both |
| [Agent](modules/core/agent/README.md) | 0.1.1 | Shared superclass for actors |
| [Contact](modules/core/contact/README.md) | 0.3.1 | Contact points and communication methods |
| [Contract](modules/core/contract/README.md) | 0.2.1 | Bilateral agreements, contract parties and direct subcontracts |
| [Document](modules/core/document/README.md) | 0.2.1 | Documents, references and technical distributions |
| [Georeferencing](modules/core/georeferencing/README.md) | 0.1.0 | Model origins, coordinate reference systems, datums and datum registry references |
| [Identifier](modules/core/identifier/README.md) | 0.1.1 | Shared ADMS/SKOS identifier contract |
| [Organization](modules/core/organization/README.md) | 0.2.1 | Organizations, units, memberships and representation |
| [Participation](modules/core/participation/README.md) | 0.3.1 | Roles of agents in business contexts |
| [Person](modules/core/person/README.md) | 0.2.1 | Core data of natural persons |
| [Status](modules/core/status/README.md) | 0.1.2 | Timestamped status assignments, history and optional conditions |
| [VSO](modules/core/vso/README.md) | 0.1.1 | Property assignments, values and units |

Domain ontologies and optional alignments are outside this distribution.
The VSO/ISOProps validation profile is included because the Status validation
contract uses its rules for property-based conditions. It is a supporting
validation dependency, not an additional ontology module.

For example, an organization can have an Address, participate in a context in
a defined role, and report a Status. A condition on that status can refer to a
measured VSO property whose datatype and unit are checked against ISOProps.

## Repository Structure

```text
modules/core/       Core ontologies, shapes, documentation, examples and fixtures
datasets/reference/ Controlled vocabularies and administrative reference data
profiles/construct-x/vso-isoprops/  Supporting validation profile
docs/               Architecture, development guides and module navigation
network/            External references and validation dependencies
scripts/            Manual validation, build, import and documentation tools
tests/              Core and supporting-dependency checks
```

## Getting Started

Install Python 3.12 or later and [uv](https://docs.astral.sh/uv/), then run:

```bash
git clone https://github.com/project-construct-x/constructx-ontologies.git
cd constructx-ontologies
uv sync --locked
uv run python scripts/validate.py
uv run pytest
```

The GitHub Actions **Validate** workflow runs only when started manually through
**Actions → Validate → Run workflow**. Pushes and pull requests do not start it.
Documentation checks cover declared files, local links and technical consistency;
they do not enforce exact chapter titles, prose, language or chapter numbering.

To validate a Status example with all required local dependencies:

```bash
uv run python scripts/validate_status.py --data modules/core/status/examples/minimal-status.ttl
```

To build the distribution or export the standalone Status validation bundle:

```bash
uv run python scripts/build.py
uv run python scripts/status_bundle.py --output build/status-bundle
```

The general build recreates `dist/`. The Status bundle can be used independently
of this checkout; its README describes validation outside the repository.

## Documentation

Start at the [documentation index](docs/README.md). Each Core module uses
`docs/00_index.md` for navigation and `docs/09_confluence-overview.md` for its
German Confluence overview. Other maintained documentation is in English;
intentional bilingual labels and original source material are retained.

The [documentation standard](modules/core/DOCUMENTATION.md) describes the shared
structure. [Documentation generation](docs/development/documentation-generation.md)
explains the optional OntoLens HTML generator and its separate installation.

## Licenses

Construct-X licenses its own code under [Apache-2.0](LICENSE) and its own
ontologies, documentation and other non-code content under [CC BY 4.0](LICENSE_non-code).
Third-party material is distributed under its applicable license. The
[NUTS 2 reference dataset](datasets/reference/administrative-territories/nuts-2/README.md#license-and-attribution),
for example, is distributed under EPL-2.0. See [NOTICE.md](NOTICE.md) for attribution.
