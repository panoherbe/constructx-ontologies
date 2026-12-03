from pathlib import Path
from urllib.parse import urldefrag, urljoin

import pytest

from documentation_checks import (
    broken_local_links,
    documentation_files,
    module_artifacts,
    rendered_document,
)
from scripts.generate_docs import read_yaml_file
from scripts.prepare_w3id_redirects import NAMESPACE


ROOT = Path(__file__).resolve().parents[1]
CORE_MODULES = sorted(path.parent for path in (ROOT / "modules/core").glob("*/module.yaml"))


@pytest.mark.parametrize("module_dir", CORE_MODULES, ids=lambda path: path.name)
def test_registered_documentation_exists(module_dir: Path) -> None:
    index = module_artifacts(module_dir).get("documentation")
    assert isinstance(index, str) and index
    assert (module_dir / index).is_file()
    for path in documentation_files(module_dir):
        assert path.is_file(), path
        assert path.stat().st_size, f"Empty documentation file: {path}"


@pytest.mark.parametrize("module_dir", CORE_MODULES, ids=lambda path: path.name)
def test_documentation_links_resolve(module_dir: Path) -> None:
    assert not (errors := broken_local_links(sorted(module_dir.rglob("*.md")))), errors


def test_landing_page_links_to_migrated_core_modules() -> None:
    page = ROOT / "index.html"
    assert not (errors := broken_local_links([page])), errors
    links = {
        urldefrag(urljoin(page.as_uri(), link["href"])).url
        for link in rendered_document(page).select("a[href]")
    }
    for module in CORE_MODULES:
        manifest = read_yaml_file(module / "module.yaml")
        if manifest["ontology_iri"].startswith(f"{NAMESPACE}/"):
            reference = module / manifest["artifacts"]["html_documentation"]
            assert reference.as_uri() in links, f"Missing landing page link to {module.name}"
