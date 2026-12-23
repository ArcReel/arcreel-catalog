"""Verify arcreel_catalog_data packaging and resource loading."""

from __future__ import annotations

import json
import subprocess
import sys
import zipfile
from pathlib import Path

from arcreel_catalog_core import load_catalog

import arcreel_catalog_data

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_package_reads_valid_root_catalog() -> None:
    manifest_bytes = arcreel_catalog_data.read_manifest_bytes()
    catalog_bytes = arcreel_catalog_data.read_catalog_bytes()

    assert manifest_bytes == (REPO_ROOT / "manifest.json").read_bytes()
    assert catalog_bytes == (REPO_ROOT / "catalog.json").read_bytes()

    loaded = load_catalog(manifest_bytes, catalog_bytes)
    assert loaded.entries
    assert loaded.builtin_providers


def test_wheel_contains_data_with_zero_runtime_deps(tmp_path: Path) -> None:
    out_dir = tmp_path / "dist"
    subprocess.run(
        ["uv", "build", "--wheel", "--out-dir", str(out_dir), str(REPO_ROOT)],
        check=True,
        capture_output=True,
        text=True,
    )
    wheels = list(out_dir.glob("arcreel_catalog_data-*.whl"))
    assert len(wheels) == 1

    expected_manifest = (REPO_ROOT / "manifest.json").read_bytes()
    expected_catalog = (REPO_ROOT / "catalog.json").read_bytes()

    with zipfile.ZipFile(wheels[0]) as archive:
        names = set(archive.namelist())
        assert "arcreel_catalog_data/__init__.py" in names
        assert "arcreel_catalog_data/manifest.json" in names
        assert "arcreel_catalog_data/catalog.json" in names
        assert archive.read("arcreel_catalog_data/manifest.json") == expected_manifest
        assert archive.read("arcreel_catalog_data/catalog.json") == expected_catalog

        metadata_name = next(name for name in names if name.endswith(".dist-info/METADATA"))
        metadata_lines = archive.read(metadata_name).decode("utf-8").splitlines()
        assert not [line for line in metadata_lines if line.startswith("Requires-Dist:")]

    venv_dir = tmp_path / "isolated-venv"
    subprocess.run(["uv", "venv", str(venv_dir), "--python", sys.executable], check=True, capture_output=True)
    subprocess.run(
        ["uv", "pip", "install", "--python", str(venv_dir / "bin" / "python"), str(wheels[0])],
        check=True,
        capture_output=True,
        text=True,
    )
    expected_version = json.loads(expected_manifest)["dataset_version"]
    probe = subprocess.run(
        [
            str(venv_dir / "bin" / "python"),
            "-c",
            (
                "import json, arcreel_catalog_data as d; "
                "m = json.loads(d.read_manifest_bytes()); "
                "c = json.loads(d.read_catalog_bytes()); "
                "print(m['dataset_version'], len(c['builtin_providers']) > 0)"
            ),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    assert probe.stdout.strip() == f"{expected_version} True"
