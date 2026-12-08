"""Prepare or check the GitHub Pages files served by the generic Core redirects."""

import argparse
import os
import re
from dataclasses import dataclass
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote, unquote

from jinja2 import Environment, FileSystemLoader
from rdflib import Graph, Literal, RDFS, SKOS, URIRef

from scripts.generate_docs import read_yaml_file, repository_root
from scripts.validate import SEMVER_RE, validate_graph_version


NAMESPACE = "https://w3id.org/constructx"
RESERVED = {"alignment", "catalog", "docs", "id", "shapes", "vocab"}


@dataclass(frozen=True)
class PublishedGraph:
    source: Path
    current: Path
    snapshot: Path
    iri: str
    version: str


def _published_graphs(manifest: Path) -> list[PublishedGraph]:
    module = manifest.parent.resolve()
    metadata = read_yaml_file(manifest)
    if not metadata["ontology_iri"].startswith(f"{NAMESPACE}/"):
        return []
    slug = module.name
    if slug != metadata["id"] or slug in RESERVED or not re.fullmatch(r"[a-z][a-z0-9-]*", slug):
        raise ValueError(f"{manifest}: invalid public Core module ID {slug!r}")
    if metadata["ontology_iri"] != f"{NAMESPACE}/{slug}":
        raise ValueError(f"{manifest}: ontology IRI must match the public module ID")

    artifacts = metadata["artifacts"]
    html = f"docs/{slug}.html"
    if artifacts["html_documentation"] != html or not (module / html).is_file():
        raise ValueError(f"{manifest}: expected the declared HTML reference at {html}")

    sources = [
        ("ontology/ontology.ttl", "ontology.ttl", module, artifacts["ontology"], metadata["ontology_iri"], metadata)
    ]
    if artifacts.get("core_shapes"):
        core = metadata["shape_sets"]["core"]
        if (
            core["graph_iri"] != f"{NAMESPACE}/shapes/{slug}/core"
            or core["artifact"] != artifacts["core_shapes"]
        ):
            raise ValueError(f"{manifest}: inconsistent Core shape graph or artifact")
        sources.append(("shapes/core.ttl", "shapes/core.ttl", module, core["artifact"], core["graph_iri"], core))

    profiles = module.parents[2] / "profiles"
    shape_sets = {"core"}
    for relative_manifest in metadata.get("publication_profiles", []):
        profile_manifest = (profiles / relative_manifest).resolve()
        if not profile_manifest.is_relative_to(profiles) or profile_manifest.name != "profile.yaml":
            raise ValueError(f"{manifest}: invalid profile manifest {relative_manifest!r}")
        profile = read_yaml_file(profile_manifest)
        name = profile["shape_set"]
        if (profile["target_module"] != slug or not re.fullmatch(r"[a-z][a-z0-9-]*", name)
                or name in shape_sets or profile["graph_iri"] != f"{NAMESPACE}/shapes/{slug}/{name}"):
            raise ValueError(f"{profile_manifest}: inconsistent or duplicate public shape set")
        shape_sets.add(name)
        filename = f"shapes/{name}.ttl"
        sources.append((filename, filename, profile_manifest.parent, profile["artifacts"]["shapes"],
                        profile["graph_iri"], profile))

    graphs = []
    for relative, filename, source_dir, artifact, iri, graph_metadata in sources:
        version = str(graph_metadata["version"])
        if not version.isascii() or not SEMVER_RE.fullmatch(version):
            raise ValueError(f"{manifest}: invalid graph version {version!r}")
        if graph_metadata["version_iri"] != f"{iri}/{version}":
            raise ValueError(f"{manifest}: invalid version or version IRI for {iri}")
        source = (source_dir / artifact).resolve()
        if not source.is_relative_to(source_dir) or not source.is_file():
            raise ValueError(f"{manifest}: missing local source {artifact!r}")
        current = module / relative
        snapshot = module / "versions" / version / filename
        for target in (current, snapshot):
            if target.resolve() != target:
                raise ValueError(f"{manifest}: public target must be a regular module-local file: {target}")
        graphs.append(PublishedGraph(source, current, snapshot, iri, version))
    return graphs


def publication_files(manifest: Path) -> dict[Path, Path]:
    """Map the current and version-specific Pages filenames to their canonical sources."""
    return {path: graph.source for graph in _published_graphs(manifest) for path in (graph.current, graph.snapshot)}


def _write_copy(target: Path, data: bytes, *, immutable: bool) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, delete=False) as temp:
        pending = Path(temp.name)
    try:
        pending.write_bytes(data)
        if immutable:
            # Windows rename and POSIX link both fail if another writer claimed the version.
            try:
                if os.name == "nt":
                    pending.rename(target)
                else:
                    os.link(pending, target)
            except FileExistsError:
                if target.read_bytes() != data:
                    raise ValueError(f"{target}: snapshot content differs; bump the graph version")
        else:
            pending.replace(target)
    finally:
        pending.unlink(missing_ok=True)


def prepare_publication(manifests: list[Path], *, check: bool = False) -> list[Path]:
    snapshots = {}
    current = {}
    for manifest in manifests:
        for entry in _published_graphs(manifest):
            data = entry.source.read_bytes()
            rdf = Graph().parse(data=data, format="turtle", publicID=entry.iri)
            errors = validate_graph_version(
                rdf, entry.iri, f"{entry.iri}/{entry.version}", entry.version, str(entry.source)
            )
            if errors:
                raise ValueError("\n".join(errors))
            if not entry.snapshot.exists():
                snapshots[entry.snapshot] = data
            elif entry.snapshot.read_bytes() != data:
                raise ValueError(f"{entry.snapshot}: snapshot content differs; bump the graph version")
            if not entry.current.is_file() or entry.current.read_bytes() != data:
                current[entry.current] = data
    if not check:
        for target, data in snapshots.items():
            _write_copy(target, data, immutable=True)
        for target, data in current.items():
            _write_copy(target, data, immutable=False)
    return [*snapshots, *current]


def _vocabulary_html(graph: Graph, metadata: dict, readme: Path, home: str) -> bytes:
    namespace = metadata["namespace"]
    subjects = {s for s in graph.subjects() if isinstance(s, URIRef) and str(s).startswith(namespace)}
    terms = []
    for subject in sorted(subjects):
        name = str(subject).removeprefix(namespace)
        labels = set(graph.objects(subject, SKOS.prefLabel)) or set(graph.objects(subject, RDFS.label))
        labels = sorted((v for v in labels if isinstance(v, Literal)),
                        key=lambda v: (v.language != "en", v.language or "", str(v)))
        terms.append((unquote(name), name, labels))
    template = Environment(
        loader=FileSystemLoader(Path(__file__).with_name("templates")),
        autoescape=True, trim_blocks=True, lstrip_blocks=True, keep_trailing_newline=True,
    ).get_template("vocabulary.html.j2")
    return template.render(metadata=metadata, terms=terms, home=home,
                           readme=quote(readme.as_posix())).encode("utf-8")


def prepare_vocabulary_versions(root: Path, *, check: bool = False, include_pages: bool = False) -> list[Path]:
    """Prepare immutable source editions and, on request, their public HTML and Turtle targets."""
    root = root.resolve()
    snapshots = {}
    current = {}
    owners = {}

    def snapshot(target: Path, data: bytes) -> None:
        if target.resolve() != target:
            raise ValueError(f"{target}: public snapshot must be a regular repository-local file")
        if not target.exists():
            snapshots[target] = data
        elif target.read_bytes() != data:
            raise ValueError(f"{target}: published vocabulary differs; bump the graph version")

    for manifest in sorted((root / "datasets/reference").rglob("dataset.yaml")):
        metadata = read_yaml_file(manifest)
        iri = metadata.get("vocabulary_iri", "")
        if not iri.startswith(f"{NAMESPACE}/vocab/"):
            continue
        path = iri.removeprefix(f"{NAMESPACE}/vocab/")
        if not re.fullmatch(r"[a-z][a-z0-9-]*(?:/[a-z][a-z0-9-]*)*", path):
            raise ValueError(f"{manifest}: invalid public vocabulary path {path!r}")
        if path in owners:
            raise ValueError(f"{manifest}: vocabulary IRI also declared in {owners[path]}")
        owners[path] = manifest
        version = str(metadata["version"])
        if (not version.isascii() or not SEMVER_RE.fullmatch(version)
                or metadata["version_iri"] != f"{iri}/{version}" or metadata["namespace"] != iri + "#"):
            raise ValueError(f"{manifest}: inconsistent vocabulary identifiers")
        source = (manifest.parent / metadata["artifacts"]["data"]).resolve()
        if not source.is_relative_to(manifest.parent) or not source.is_file():
            raise ValueError(f"{manifest}: missing dataset-local Turtle artifact")
        data = source.read_bytes()
        graph = Graph().parse(data=data, format="turtle", publicID=iri)
        errors = validate_graph_version(graph, iri, metadata["version_iri"], version, str(source))
        if errors:
            raise ValueError("\n".join(errors))
        editions = manifest.parent / "versions" / "w3id"
        snapshot(editions / f"{version}.ttl", data)
        if not include_pages:
            continue

        public = root / "datasets/published" / path
        snapshot(public / "versions" / f"{version}.ttl", data)
        # Older w3id editions retain their original bytes, including after a fresh checkout.
        for edition in sorted(editions.glob("*.ttl")):
            if edition.stem == version:
                continue
            if not edition.stem.isascii() or not SEMVER_RE.fullmatch(edition.stem):
                raise ValueError(f"{edition}: invalid vocabulary edition filename")
            archived = edition.read_bytes()
            rdf = Graph().parse(data=archived, format="turtle", publicID=iri)
            errors = validate_graph_version(rdf, iri, f"{iri}/{edition.stem}", edition.stem, str(edition))
            if errors:
                raise ValueError("\n".join(errors))
            snapshot(public / "versions" / edition.name, archived)

        readme = (manifest.parent / metadata["artifacts"]["documentation"]).resolve()
        if not readme.is_relative_to(manifest.parent) or not readme.is_file():
            raise ValueError(f"{manifest}: missing dataset-local documentation")
        home = Path(os.path.relpath(root, public)).as_posix()
        html = _vocabulary_html(graph, metadata, readme.relative_to(root), home)
        for name, content in (("data.ttl", data), ("index.html", html)):
            target = public / name
            if target.resolve() != target:
                raise ValueError(f"{target}: public target must be a regular repository-local file")
            previous = target.read_bytes() if target.is_file() else None
            if previous is not None and name == "index.html":
                previous = previous.replace(b"\r\n", b"\n")
            if previous != content:
                current[target] = content
    if not check:
        for target, data in snapshots.items():
            _write_copy(target, data, immutable=True)
        for target, data in current.items():
            _write_copy(target, data, immutable=False)
    return [*snapshots, *current]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report missing or stale files without writing.")
    args = parser.parse_args()
    root = repository_root()
    manifests = sorted((root / "modules/core").glob("*/module.yaml"))
    try:
        changed = prepare_publication(manifests, check=args.check)
        changed.extend(prepare_vocabulary_versions(root, check=args.check, include_pages=True))
    except ValueError as exc:
        parser.exit(1, f"{exc}\n")
    for path in changed:
        print(path.relative_to(root).as_posix())
    if args.check and changed:
        parser.exit(1, "The listed Pages files need to be regenerated.\n")
    print("Core publication files are up to date.")


if __name__ == "__main__":
    main()
