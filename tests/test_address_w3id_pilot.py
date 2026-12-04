from pathlib import Path

import pytest
import yaml
from bs4 import BeautifulSoup
from pyshacl import validate
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, OWL, RDF, SH

from scripts.prepare_w3id_redirects import prepare_publication, publication_files


MODULE = Path(__file__).resolve().parents[1] / "modules/core/address"
ADDRESS = Namespace("https://w3id.org/constructx/address#")
SHAPES = Namespace("https://w3id.org/constructx/shapes/address/core#")


def test_active_address_identifiers_and_validation() -> None:
    manifest = MODULE / "module.yaml"
    metadata = yaml.safe_load(manifest.read_text(encoding="utf-8"))
    ontology = Graph().parse(MODULE / metadata["artifacts"]["ontology"])
    core = metadata["shape_sets"]["core"]
    shapes = Graph().parse(MODULE / core["artifact"])

    assert metadata["namespace"] == str(ADDRESS)
    assert core["namespace"] == str(SHAPES)
    for graph, iri, version in (
        (ontology, metadata["ontology_iri"], metadata["version"]),
        (shapes, core["graph_iri"], core["version"]),
    ):
        assert (URIRef(iri), OWL.versionIRI, URIRef(f"{iri}/{version}")) in graph
        assert (URIRef(iri), OWL.versionInfo, Literal(version)) in graph
        assert (URIRef(iri), DCTERMS.publisher, URIRef(metadata["publisher"])) in graph

    assert (ADDRESS.Address, RDF.type, OWL.Class) in ontology
    assert (SHAPES.AddressShape, SH.targetClass, ADDRESS.Address) in shapes
    for fixture in sorted((MODULE / "tests").glob("*/*.ttl")):
        data = Graph().parse(fixture)
        conforms, report, message = validate(data, shacl_graph=shapes, ont_graph=ontology)
        assert conforms == (fixture.parent.name == "valid"), message
        if not conforms:
            assert any(str(path).startswith(str(ADDRESS)) for path in report.objects(None, SH.resultPath))


@pytest.mark.parametrize(("slug", "anchor"), [
    ("address", "Address"), ("agent", "Agent"), ("contact", "ContactPoint"),
    ("person", "Person"),
    ("organization", "Organization"),
    ("identifier", "metadata"),
    ("document", "Document"),
    ("vso", "AssignedProperty"),
    ("status", "StatusAssignment"),
    ("participation", "Participation"),
    ("contract", "Contract"),
])
def test_public_files_and_html_download_match_the_active_manifest(slug: str, anchor: str) -> None:
    module = MODULE.parent / slug
    metadata = yaml.safe_load((module / "module.yaml").read_text(encoding="utf-8"))
    assert metadata["ontology_iri"] == f"https://w3id.org/constructx/{slug}"
    artifacts = metadata["artifacts"]
    ontology = module / artifacts["ontology"]
    assert (module / "ontology/ontology.ttl").read_bytes() == ontology.read_bytes()
    for public_file, canonical in publication_files(module / "module.yaml").items():
        assert public_file.read_bytes() == canonical.read_bytes()
    assert (module / "versions" / metadata["version"] / "ontology.ttl").read_bytes() == ontology.read_bytes()
    shapes = module / "shapes/core.ttl"
    if artifacts["core_shapes"]:
        assert shapes.read_bytes() == (module / artifacts["core_shapes"]).read_bytes()
        version = metadata["shape_sets"]["core"]["version"]
        assert (module / "versions" / version / "shapes/core.ttl").read_bytes() == shapes.read_bytes()
    else:
        assert not shapes.exists()
    page = module / artifacts["html_documentation"]
    html = BeautifulSoup(page.read_bytes(), "html.parser")
    assert html.find(id=anchor) is not None
    download = html.find("a", href=f"downloads/{ontology.name}")
    assert download is not None
    assert (page.parent / download["href"]).read_bytes() == ontology.read_bytes()


def test_versioned_core_imports_have_matching_snapshots() -> None:
    base = "https://w3id.org/constructx/"
    core = MODULE.parent
    available = set()
    for snapshot in core.glob("*/versions/*/**/*.ttl"):
        module, _, version, *filename = snapshot.relative_to(core).parts
        if filename == ["ontology.ttl"]:
            graph_iri = base + module
        else:
            assert len(filename) == 2 and filename[0] == "shapes", snapshot
            graph_iri = f"{base}shapes/{module}/{snapshot.stem}"
        graph = Graph().parse(snapshot, format="turtle")
        version_iri = URIRef(f"{graph_iri}/{version}")
        assert list(graph.objects(URIRef(graph_iri), OWL.versionIRI)) == [version_iri]
        available.add(version_iri)

    for manifest in core.glob("*/module.yaml"):
        artifacts = yaml.safe_load(manifest.read_text(encoding="utf-8"))["artifacts"]
        for key in ("ontology", "core_shapes"):
            if artifacts.get(key):
                graph = Graph().parse(manifest.parent / artifacts[key], format="turtle")
                for imported in graph.objects(None, OWL.imports):
                    if str(imported).startswith(base) and str(imported).rsplit("/", 1)[-1][:1].isdigit():
                        assert imported in available, (manifest, imported)


def graph_bytes(iri: str, version: str) -> bytes:
    return (
        "@prefix owl: <http://www.w3.org/2002/07/owl#> .\n"
        f'<{iri}> a owl:Ontology ; owl:versionIRI <{iri}/{version}> ; owl:versionInfo "{version}" .\n'
    ).encode()


def test_new_module_publishes_from_its_own_manifest_and_detects_stale_copies(tmp_path: Path) -> None:
    module = tmp_path / "modules/core/site-access"
    for folder in ("docs", "ontology", "shapes"):
        (module / folder).mkdir(parents=True)
    source = module / "ontology/conx-sa.ttl"
    shapes = module / "shapes/conx-sa-extra.shacl.ttl"
    iri = "https://w3id.org/constructx/site-access"
    shape_iri = "https://w3id.org/constructx/shapes/site-access/core"
    source.write_bytes(graph_bytes(iri, "1.0.0"))
    shapes.write_bytes(graph_bytes(shape_iri, "0.2.0"))
    (module / "docs/site-access.html").write_text("<html></html>", encoding="utf-8")
    manifest = module / "module.yaml"
    metadata = {
        "id": "site-access",
        "ontology_iri": "https://www.construct-x.org/ontology/site-access",
        "version": "1.0.0",
        "version_iri": iri + "/1.0.0",
        "artifacts": {
            "html_documentation": "docs/site-access.html",
            "ontology": "ontology/conx-sa.ttl",
            "core_shapes": "shapes/conx-sa-extra.shacl.ttl",
        },
        "shape_sets": {"core": {
            "graph_iri": shape_iri,
            "version": "0.2.0",
            "version_iri": shape_iri + "/0.2.0",
            "artifact": "shapes/conx-sa-extra.shacl.ttl",
        }},
    }
    manifest.write_text(yaml.safe_dump(metadata), encoding="utf-8")
    ontology_target, shapes_target = module / "ontology/ontology.ttl", module / "shapes/core.ttl"
    assert prepare_publication([manifest]) == []
    assert not ontology_target.exists() and not shapes_target.exists()

    metadata["ontology_iri"] = iri
    manifest.write_text(yaml.safe_dump(metadata), encoding="utf-8")
    snapshot = module / "versions/1.0.0/ontology.ttl"
    shape_snapshot = module / "versions/0.2.0/shapes/core.ttl"
    targets = {ontology_target, shapes_target, snapshot, shape_snapshot}
    assert set(prepare_publication([manifest], check=True)) == targets
    assert not any(p.exists() for p in targets)
    prepare_publication([manifest])
    assert ontology_target.read_bytes() == source.read_bytes()
    assert shapes_target.read_bytes() == shapes.read_bytes()
    assert prepare_publication([manifest]) == []

    ontology_target.write_bytes(b"# Stale current copy\n")
    assert prepare_publication([manifest], check=True) == [ontology_target]
    assert ontology_target.read_bytes() != source.read_bytes()
    prepare_publication([manifest])
    assert ontology_target.read_bytes() == source.read_bytes()

    original = snapshot.read_bytes()
    source.write_bytes(original + b"# Same version, different bytes\n")
    for check in (True, False):
        with pytest.raises(ValueError, match="bump the graph version"):
            prepare_publication([manifest], check=check)
    assert original == snapshot.read_bytes() == ontology_target.read_bytes()

    metadata.update(version="1.0.1", version_iri=iri + "/1.0.1")
    manifest.write_text(yaml.safe_dump(metadata), encoding="utf-8")
    with pytest.raises(ValueError, match="owl:versionIRI"):
        prepare_publication([manifest])
    next_snapshot = module / "versions/1.0.1/ontology.ttl"
    assert not next_snapshot.exists()
    source.write_bytes(graph_bytes(iri, "1.0.1"))
    assert set(prepare_publication([manifest])) == {next_snapshot, ontology_target}
    assert next_snapshot.read_bytes() == ontology_target.read_bytes() == source.read_bytes()
    assert snapshot.read_bytes() == original
    assert shape_snapshot.read_bytes() == shapes.read_bytes()
