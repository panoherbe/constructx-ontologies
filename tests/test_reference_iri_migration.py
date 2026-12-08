from pathlib import Path

import yaml
from rdflib import DCTERMS, Graph, Literal, OWL, RDF, URIRef


ROOT = Path(__file__).resolve().parents[1]
BASE = "https://w3id.org/constructx/"
PUBLISHER = URIRef(BASE + "id/organization/ecbe8336-94ab-5c11-8220-94f260963eb2/revision/1")
OLD = "https://www.construct-x.org/"
VOCAB = BASE + "vocab/"


def test_active_core_data_and_rules_use_the_public_reference_namespace() -> None:
    for folder in (ROOT / "modules/core", ROOT / "profiles/construct-x/vso-isoprops"):
        for path in folder.rglob("*.ttl"):
            if "versions" in path.relative_to(folder).parts:
                continue
            text = path.read_text(encoding="utf-8-sig").replace("[.]", ".")
            assert OLD + "vocab/" not in text and OLD + "id/" not in text, path

    for manifest in (ROOT / "modules/core").glob("*/module.yaml"):
        metadata = yaml.safe_load(manifest.read_text(encoding="utf-8"))
        assert metadata["publisher"] == str(PUBLISHER)
        for key in ("ontology", "core_shapes"):
            artifact = metadata["artifacts"].get(key)
            if artifact:
                graph = Graph().parse(manifest.parent / artifact)
                ontology, = graph.subjects(RDF.type, OWL.Ontology)
                assert set(graph.objects(ontology, DCTERMS.publisher)) == {PUBLISHER}


def test_reference_vocabularies_use_hash_namespaces_for_terms() -> None:
    required = {
        "address-role#PostalAddressRole", "country#DEU", "administrative-area/iso-3166-2-de#DE-NW",
        "identifier-scheme#iso-3166-1-alpha-2", "identifier-scheme#nuts-2", "administrative-area/nuts-2#DEA5",
    }
    found = set()
    for path in (ROOT / "datasets/reference").rglob("dataset.yaml"):
        metadata = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not metadata["vocabulary_iri"].startswith(VOCAB):
            continue
        canonical = path.parent / metadata["artifacts"]["data"]
        version = metadata["version"]
        snapshot = path.parent / "versions" / "w3id" / f"{version}.ttl"
        assert canonical.read_bytes() == snapshot.read_bytes(), path
        graph = Graph().parse(canonical)
        assert set(graph.objects(URIRef(metadata["vocabulary_iri"]), DCTERMS.publisher)) == {PUBLISHER}
        for s, p, o in graph:
            for term in (s, p, o, o.datatype if isinstance(o, Literal) else None):
                if isinstance(term, URIRef):
                    iri = str(term)
                    assert not iri.startswith((OLD + "vocab/", OLD + "id/")), (path, iri)
                    assert not iri.startswith((BASE + "id/country/", BASE + "id/administrative-area/",
                                               BASE + "id/organization/construct-x")), (path, iri)
                    if iri.startswith(metadata["vocabulary_iri"] + "/"):
                        assert iri == metadata["version_iri"], (path, iri)
                    if iri.startswith(metadata["namespace"]):
                        found.add(iri.removeprefix(VOCAB))
    assert required <= found


def test_persistent_id_resources_use_revision_bound_iris() -> None:
    expected = {PUBLISHER}
    for folder in ("modules/core/vso/examples", "profiles/construct-x/vso-isoprops/examples"):
        for path in (ROOT / folder).glob("*.ttl"):
            graph = Graph().parse(path)
            expected.update(value for value in graph.objects(None, URIRef(BASE + "vso#hasPropertyReference"))
                            if str(value).startswith(BASE + "id/"))
    for iri in expected:
        kind, guid, revision, number = str(iri).removeprefix(BASE + "id/").split("/")
        assert revision == "revision" and int(number) > 0
        directory = ROOT / "datasets/reference/objects" / kind / guid
        record = Graph().parse(directory / revision / f"{number}.ttl")
        obj = URIRef(f"{BASE}id/{kind}/{guid}")
        assert (iri, DCTERMS.isVersionOf, obj) in record
        current = Graph().parse(directory / "current.ttl")
        latest, = current.objects(obj, DCTERMS.hasVersion)
        latest_number = int(str(latest).rsplit("/", 1)[1])
        assert latest_number == max(int(path.stem) for path in (directory / revision).glob("*.ttl"))
        assert (latest, DCTERMS.isVersionOf, obj) in Graph().parse(directory / revision / f"{latest_number}.ttl")
