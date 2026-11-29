"""The PyPI description: the README with every relative link made absolute.

PyPI shows the README without the repository around it, so the build hook in
``pyproject.toml`` rewrites relative image sources and links. These tests
render the description the way the build does and check the result.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
RAW = "https://raw.githubusercontent.com/locense/solidworks-mcp-python-patched/main/"
BLOB = "https://github.com/locense/solidworks-mcp-python-patched/blob/main/"


@pytest.fixture(scope="module")
def description(tmp_path_factory: pytest.TempPathFactory) -> str:
    """The package description, rendered by the build hook's own CLI."""
    out = tmp_path_factory.mktemp("pypi") / "README.md"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "hatch_fancy_pypi_readme",
            "pyproject.toml",
            "-o",
            str(out),
        ],
        cwd=ROOT,
        check=True,
        # The README has symbols the Windows console code page can't encode.
        env={**os.environ, "PYTHONUTF8": "1"},
    )
    return out.read_text(encoding="utf-8")


def test_no_relative_image_or_link_is_left(description: str) -> None:
    relative = re.findall(
        r'\]\((?!https?://|#|mailto:)[^)\s]+\)|(?:src|href)="(?!https?://|#|mailto:)[^"]+"',
        description,
    )

    assert relative == []


def test_upstream_documentation_is_linked(description: str) -> None:
    assert f"]({BLOB}README.upstream.md)" in description


def test_file_links_open_on_github(description: str) -> None:
    assert f"]({BLOB}LICENSE)" in description


def test_absolute_urls_and_anchors_are_untouched(description: str) -> None:
    assert "](https://www.python.org/downloads/)" in description
    assert (
        "https://github.com/locense/solidworks-mcp-python-patched/blob/main/https"
        not in description
    )


def test_the_patch_version_and_source_survive(description: str) -> None:
    assert "2.2.0.post1" in description
    assert "locense/solidworks-mcp-python-patched" in description
