"""Regenerate the Address documentation at the path declared by its active manifest."""

from scripts.generate_docs import generate_ontology_page, repository_root
from scripts.prepare_w3id_redirects import prepare_publication


def main() -> None:
    manifest = repository_root() / "modules/core/address/module.yaml"
    page = generate_ontology_page(manifest)
    if page is None:
        raise RuntimeError(f"Missing ontology declared in {manifest}")
    prepare_publication([manifest])
    print(page)


if __name__ == "__main__":
    main()
