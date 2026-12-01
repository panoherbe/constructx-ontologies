"""Prepare or check the GitHub Pages files served by the generic Core redirects."""

import argparse
import re
from pathlib import Path
from tempfile import NamedTemporaryFile

from scripts.generate_docs import read_yaml_file, repository_root


NAMESPACE = "https://w3id.org/constructx"
RESERVED = {"alignment", "catalog", "docs", "id", "shapes", "vocab"}


def publication_files(manifest: Path) -> dict[Path, Path]:
    """Return each public Turtle filename and its canonical source."""
    module = manifest.parent.resolve()
    metadata = read_yaml_file(manifest)
    if not metadata["ontology_iri"].startswith(f"{NAMESPACE}/"):
        return {}
    slug = module.name
    if slug != metadata["id"] or slug in RESERVED or not re.fullmatch(r"[a-z][a-z0-9-]*", slug):
        raise ValueError(f"{manifest}: invalid public Core module ID {slug!r}")
    if metadata["ontology_iri"] != f"{NAMESPACE}/{slug}":
        raise ValueError(f"{manifest}: ontology IRI must match the public module ID")

    artifacts = metadata["artifacts"]
    html = f"docs/{slug}.html"
    if artifacts["html_documentation"] != html or not (module / html).is_file():
        raise ValueError(f"{manifest}: expected the declared HTML reference at {html}")

    sources = {"ontology/ontology.ttl": artifacts["ontology"]}
    if artifacts.get("core_shapes"):
        core = metadata["shape_sets"]["core"]
        if (
            core["graph_iri"] != f"{NAMESPACE}/shapes/{slug}/core"
            or core["artifact"] != artifacts["core_shapes"]
        ):
            raise ValueError(f"{manifest}: inconsistent Core shape graph or artifact")
        sources["shapes/core.ttl"] = core["artifact"]

    files = {}
    for relative, artifact in sources.items():
        source = (module / artifact).resolve()
        target = module / relative
        if not source.is_relative_to(module) or not source.is_file():
            raise ValueError(f"{manifest}: missing module-local source {artifact!r}")
        if target.resolve() != target:
            raise ValueError(f"{manifest}: public target must be a regular module-local file: {target}")
        files[target] = source
    return files


def prepare_publication(manifests: list[Path], *, check: bool = False) -> list[Path]:
    files = {}
    for manifest in manifests:
        files.update(publication_files(manifest))
    changed = []
    for target, source in files.items():
        data = source.read_bytes()
        if target.is_file() and target.read_bytes() == data:
            continue
        changed.append(target)
        if not check:
            target.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile(dir=target.parent, delete=False) as temp:
                pending = Path(temp.name)
            try:
                pending.write_bytes(data)
                pending.replace(target)
            finally:
                pending.unlink(missing_ok=True)
    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report missing or stale files without writing.")
    args = parser.parse_args()
    root = repository_root()
    manifests = sorted((root / "modules/core").glob("*/module.yaml"))
    changed = prepare_publication(manifests, check=args.check)
    for path in changed:
        print(path.relative_to(root).as_posix())
    if args.check and changed:
        parser.exit(1, "The listed Pages files need to be regenerated.\n")
    print("Core publication files are up to date.")


if __name__ == "__main__":
    main()
