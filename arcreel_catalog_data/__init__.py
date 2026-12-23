"""Bundled official model catalog data for ArcReel."""

from __future__ import annotations

from importlib.resources import files
from pathlib import Path

MANIFEST_FILENAME = "manifest.json"
CATALOG_FILENAME = "catalog.json"


def _read_data_file(filename: str) -> bytes:
    resource = files(__package__).joinpath(filename)
    if resource.is_file():
        return resource.read_bytes()
    repo_root_file = Path(__file__).resolve().parent.parent / filename
    if repo_root_file.is_file():
        return repo_root_file.read_bytes()
    raise FileNotFoundError(f"Catalog data file not found: {filename}")


def read_manifest_bytes() -> bytes:
    """Return the raw bytes of the bundled catalog manifest.json."""
    return _read_data_file(MANIFEST_FILENAME)


def read_catalog_bytes() -> bytes:
    """Return the raw bytes of the bundled catalog.json."""
    return _read_data_file(CATALOG_FILENAME)


__all__ = [
    "CATALOG_FILENAME",
    "MANIFEST_FILENAME",
    "read_catalog_bytes",
    "read_manifest_bytes",
]
