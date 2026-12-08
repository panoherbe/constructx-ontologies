import json

import pytest
import yaml
from bs4 import BeautifulSoup
from pyshacl import validate
from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, RDFS, SH, SKOS, URIRef

from scripts.validate_contract import (
    CONTRACT, CORE, PARTICIPATION_ONTOLOGY, PARTICIPATION_SHAPES, VOCABULARIES,
    validate_contracts,
)

C = Namespace("https://w3id.org/constructx/contract#")
PART = Namespace("https://w3id.org/constructx/participation#")
ROLE = Namespace("https://w3id.org/constructx/vocab/participation-role#")
AGENT = Namespace("https://w3id.org/constructx/agent#")
ORG = Namespace("https://w3id.org/constructx/organization#")
EX = Namespace("https://example.org/contracts/")
EXAMPLE = CONTRACT / "examples/school-project.ttl"
CHAIN = CONTRACT / "examples/school-subcontracts.ttl"
SCHOOL = Namespace("https://example.org/school-contracts/")
TYPES = Namespace("https://w3id.org/constructx/vocab/contract-type#")
MINIMAL = CONTRACT / "tests/valid/minimal.ttl"


def test_html_graph_and_reference_match_contract_ontology():
    html = (CONTRACT / "docs/contract.html").read_text(encoding="utf-8")
    graph, _ = json.JSONDecoder().raw_decode(html.split("window.ontolensVisualization = ", 1)[1])
    edges = {item["data"]["href"]: item["data"] for item in graph["elements"]["edges"]
             if item["data"]["edgeKind"] == "object-property"}
    assert edges["#hasProjectContext"]["source"] == str(C.Contract)
    party_edge = edges["#hasContractParticipation"]
    assert (party_edge["source"], party_edge["target"]) == (str(C.Contract), str(C.ContractParticipation))
    soup = BeautifulSoup(html, "html.parser")
    party_reference = soup.find("article", id="hasContractParticipation")
    assert party_reference.find("a", href=str(PART.hasParticipation))
    ontology = Graph().parse(CONTRACT / "ontology/conx-contract.ttl")
    defined_properties = {str(term) for term in ontology.subjects(RDF.type, OWL.ObjectProperty)
                          if str(term).startswith(str(C))}
    documented_properties = {soup.select_one(f"{anchor} a.term-iri")["href"] for anchor in edges}
    assert documented_properties == defined_properties


def test_contract_extends_participation_and_declares_project_reference():
    ontology = Graph().parse(CONTRACT / "ontology/conx-contract.ttl")
    assert (C.ContractParticipation, RDFS.subClassOf, PART.Participation) in ontology
    assert (C.hasContractParticipation, RDF.type, OWL.ObjectProperty) in ontology
    assert (C.hasContractParticipation, RDFS.subPropertyOf, PART.hasParticipation) in ontology
    assert (C.hasContractParticipation, RDFS.domain, C.Contract) in ontology
    assert (C.hasContractParticipation, RDFS.range, C.ContractParticipation) in ontology
    assert (C.hasProjectContext, RDF.type, OWL.ObjectProperty) in ontology
    assert (C.hasProjectContext, RDFS.domain, C.Contract) in ontology
    assert not list(ontology.objects(C.hasProjectContext, RDFS.range))


def test_contract_imports_the_pinned_participation_ontology():
    contract = Graph().parse(CONTRACT / "ontology/conx-contract.ttl")
    participation = Graph().parse(PARTICIPATION_ONTOLOGY)
    metadata = yaml.safe_load((CONTRACT / "module.yaml").read_text(encoding="utf-8"))
    dependency = next(item for item in metadata["dependencies"] if item["id"] == "participation")
    version = URIRef("https://w3id.org/constructx/participation/0.3.1")
    assert (URIRef(metadata["ontology_iri"]), OWL.imports, version) in contract
    assert (URIRef(dependency["ontology_iri"]), OWL.versionIRI, version) in participation
    assert dependency["relation"] == "imported"
    assert dependency["version_iri"] == str(version)


def test_shape_import_resolves_to_the_local_participation_version():
    shapes = Graph().parse(CONTRACT / "shapes/conx-contract-core.shacl.ttl")
    inherited = Graph().parse(PARTICIPATION_SHAPES)
    assert set(shapes.objects(None, OWL.imports)) == set(inherited.objects(None, OWL.versionIRI))
    conforms, _, report = validate(Graph(), shacl_graph=shapes + inherited, meta_shacl=True)
    assert conforms, report


def assert_invalid(graph, *expected_codes):
    conforms, results, report = validate_contracts(graph)
    assert not conforms, report
    messages = list(results.objects(None, SH.resultMessage))
    for code in expected_codes:
        assert any(f"[{code}]" in str(message) for message in messages), report


@pytest.mark.parametrize("path", [MINIMAL, EXAMPLE, CHAIN], ids=lambda p: p.stem)
def test_valid_contracts(path):
    conforms, _, report = validate_contracts(Graph().parse(path))
    assert conforms, report


@pytest.mark.parametrize(("filename", "codes"), [
    ("third-party.ttl", ["CONTRACT-003", "CONTRACT-005"]),
    ("same-agent.ttl", ["CONTRACT-006"]),
])
def test_invalid_contracts(filename, codes):
    assert_invalid(Graph().parse(CONTRACT / "tests/invalid" / filename), *codes)


def test_query_finds_two_distinct_agreements_for_the_same_project_and_parties():
    graph = Graph().parse(EXAMPLE)
    query = (CONTRACT / "tests/queries/project-contract-parties.rq").read_text(encoding="utf-8")
    assert [tuple(row) for row in graph.query(query)] == [
        (EX.school, EX.planning, EX.city, EX.office),
        (EX.school, EX.supervision, EX.city, EX.office),
    ]


def test_one_party_is_missing():
    graph = Graph().parse(MINIMAL)
    graph.remove((EX.planningContractor, None, None))
    graph.remove((EX.planning, C.hasContractParticipation, EX.planningContractor))
    assert_invalid(graph, "CONTRACT-003", "CONTRACT-005")


def test_two_different_clients_cannot_replace_a_contractor():
    graph = Graph().parse(MINIMAL)
    graph.set((EX.planningContractor, PART.hasRole, ROLE.CommissioningPartyRole))
    assert_invalid(graph, "CONTRACT-004", "CONTRACT-005")


def test_other_roles_cannot_fill_a_contract_party_slot():
    graph = Graph().parse(MINIMAL)
    graph.set((EX.planningContractor, PART.hasRole, ROLE.EngineerRole))
    assert_invalid(graph, "CONTRACT-005", "CONTRACT-008")


def test_contract_uses_two_specialized_assignments():
    graph = Graph().parse(MINIMAL)
    graph.set((EX.planningContractor, RDF.type, PART.Participation))
    assert_invalid(graph, "CONTRACT-003")


def test_participation_points_back_to_contract_even_if_project_is_known():
    graph = Graph().parse(EXAMPLE)
    graph.set((EX.planningClient, PART.hasContext, EX.school))
    assert_invalid(graph, "CONTRACT-007", "CONTRACT-010")


@pytest.mark.parametrize(("predicate", "code"), [
    (PART.hasParticipation, "PART-061"),
    (C.hasContractParticipation, "CONTRACT-010"),
])
def test_outgoing_navigation_cannot_borrow_a_party_from_another_agreement(predicate, code):
    graph = Graph().parse(EXAMPLE)
    graph.add((EX.planning, predicate, EX.supervisionClient))
    assert_invalid(graph, code)


def test_ordinary_engineer_cannot_be_linked_as_a_contract_party():
    graph = Graph().parse(EXAMPLE)
    graph.add((EX.planning, C.hasContractParticipation, EX.designEngineer))
    assert_invalid(graph, "CONTRACT-009")


def test_only_contracts_can_use_the_specialized_link():
    graph = Graph().parse(MINIMAL)
    graph.remove((EX.planning, RDF.type, C.Contract))
    assert_invalid(graph, "CONTRACT-001")


def test_explicit_context_is_sufficient_for_counting():
    graph = Graph().parse(MINIMAL)
    graph.remove((EX.planning, C.hasContractParticipation, None))
    conforms, _, report = validate_contracts(graph)
    assert conforms, report


@pytest.mark.parametrize("keep_specialized", [False, True])
def test_generic_links_remain_valid_and_do_not_double_count_parties(keep_specialized):
    graph = Graph().parse(MINIMAL)
    for party in list(graph.objects(EX.planning, C.hasContractParticipation)):
        graph.add((EX.planning, PART.hasParticipation, party))
        if not keep_specialized:
            graph.remove((EX.planning, C.hasContractParticipation, party))
    conforms, _, report = validate_contracts(graph)
    assert conforms, report


@pytest.mark.parametrize("project", [Literal("School project"), BNode()])
def test_project_reference_requires_an_iri(project):
    graph = Graph().parse(MINIMAL)
    graph.add((EX.planning, C.hasProjectContext, project))
    assert_invalid(graph, "CONTRACT-002")


def test_project_reference_requires_a_typed_contract():
    graph = Graph().parse(MINIMAL)
    graph.remove((EX.planning, RDF.type, C.Contract))
    graph.add((EX.planning, C.hasProjectContext, EX.school))
    assert_invalid(graph, "CONTRACT-001")


def test_inherited_rules_require_an_agent_and_one_role():
    graph = Graph().parse(MINIMAL)
    graph.remove((EX.office, RDF.type, AGENT.Agent))
    graph.add((EX.planningClient, PART.hasRole, ROLE.ContractorRole))
    assert_invalid(graph, "PART-013", "PART-021")


def test_party_can_be_an_organization():
    graph = Graph().parse(MINIMAL)
    graph.set((EX.office, RDF.type, ORG.Organization))
    conforms, _, report = validate_contracts(
        graph, ontologies=[CORE / "organization/ontology/conx-org.ttl"]
    )
    assert conforms, report


def test_subcontract_axioms_and_bilingual_contract_types():
    ontology = Graph().parse(CONTRACT / "ontology/conx-contract.ttl")
    assert (C.hasSubcontract, OWL.inverseOf, C.isSubcontractOf) in ontology
    for prop in (C.hasSubcontract, C.isSubcontractOf):
        assert (prop, RDFS.domain, C.Contract) in ontology
        assert (prop, RDFS.range, C.Contract) in ontology
        assert (prop, RDF.type, OWL.TransitiveProperty) not in ontology
    assert (C.hasContractType, RDFS.domain, C.Contract) in ontology
    assert (C.hasContractType, RDFS.range, C.ContractType) in ontology
    assert (C.ContractType, RDFS.subClassOf, SKOS.Concept) in ontology

    vocabulary = Graph().parse(VOCABULARIES / "contract-type/contract-type.ttl")
    scheme = URIRef("https://w3id.org/constructx/vocab/contract-type")
    terms = set(vocabulary.objects(scheme, SKOS.hasTopConcept))
    assert terms == {TYPES[name] for name in ("works", "construction", "design", "service",
                                              "supply", "rental", "framework")}
    for term in terms:
        assert (term, RDF.type, C.ContractType) in vocabulary
        assert (term, SKOS.inScheme, scheme) in vocabulary
        assert {label.language for label in vocabulary.objects(term, SKOS.prefLabel)} == {"de", "en"}


@pytest.mark.parametrize("direction", ["forward", "inverse", "both"])
def test_direct_subcontract_query_and_optional_classification(direction):
    data = Graph().parse(CHAIN)
    parent, child = SCHOOL.construction, SCHOOL.electricalDesign
    if direction != "forward":
        data.add((child, C.isSubcontractOf, parent))
    if direction == "inverse":
        data.remove((parent, C.hasSubcontract, child))
    data.add((child, C.hasContractType, TYPES.service))
    conforms, _, report = validate_contracts(data)
    assert conforms, report
    query = (CONTRACT / "tests/queries/direct-subcontracts.rq").read_text(encoding="utf-8")
    assert set(map(tuple, data.query(query))) == {
        (parent, child, category, SCHOOL.nordbau, SCHOOL.lichtplan)
        for category in (TYPES.design, TYPES.service)
    }
    data.remove((child, C.hasContractType, None))
    assert list(map(tuple, data.query(query))) == [(parent, child, None, SCHOOL.nordbau, SCHOOL.lichtplan)]


def test_shared_project_does_not_imply_a_subcontract():
    query = (CONTRACT / "tests/queries/direct-subcontracts.rq").read_text(encoding="utf-8")
    assert not list(Graph().parse(EXAMPLE).query(query))


def test_multilevel_chain_is_direct_and_mixed_direction_cycle_fails():
    data = Graph().parse(CHAIN) + Graph().parse(MINIMAL)
    data.add((EX.planning, C.isSubcontractOf, SCHOOL.electricalDesign))
    conforms, _, report = validate_contracts(data)
    assert conforms, report
    query = (CONTRACT / "tests/queries/direct-subcontracts.rq").read_text(encoding="utf-8")
    assert {(row.parent, row.subcontract) for row in data.query(query)} == {
        (SCHOOL.construction, SCHOOL.electricalDesign), (SCHOOL.electricalDesign, EX.planning)
    }
    data.add((EX.planning, C.hasSubcontract, SCHOOL.construction))
    assert_invalid(data, "CONTRACT-012")


@pytest.mark.parametrize("prop", [C.hasSubcontract, C.isSubcontractOf])
def test_subcontract_endpoints_and_self_reference(prop):
    data = Graph().parse(MINIMAL)
    data.add((EX.planning, prop, EX.city))
    assert_invalid(data, "CONTRACT-011")
    data.remove((EX.planning, prop, EX.city))
    data.add((EX.city, prop, EX.planning))
    assert_invalid(data, "CONTRACT-001")
    data.remove((EX.city, prop, EX.planning))
    data.add((EX.planning, prop, EX.planning))
    assert_invalid(data, "CONTRACT-012")


@pytest.mark.parametrize("value", [Literal("design"), ROLE.ContractorRole, EX.unregistered])
def test_contract_type_requires_a_classified_scheme_member(value):
    data = Graph().parse(MINIMAL)
    data.add((EX.planning, C.hasContractType, value))
    data.add((EX.unregistered, RDF.type, C.ContractType))
    assert_invalid(data, "CONTRACT-013")


def test_old_commissioning_assignment_requires_role_migration():
    data = Graph().parse(MINIMAL)
    data.set((EX.planningClient, PART.hasRole, ROLE.ClientRole))
    assert_invalid(data, "CONTRACT-004", "CONTRACT-008")
