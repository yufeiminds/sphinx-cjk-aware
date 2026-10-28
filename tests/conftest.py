"""Pytest fixtures for the sphinx-cjk-aware test suite."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest
from sphinx.application import Sphinx

from tests.support import build_project

BuildProject = Callable[..., tuple[Sphinx, Path]]
BuildHtml = Callable[..., Path]


@pytest.fixture
def build(tmp_path: Path) -> BuildProject:
    """Build a one-page project; returns ``(app, outdir)``.

    ``subdir`` isolates multiple builds within one test.
    """

    def _build(rst: str, *, subdir: str | None = None, **kwargs) -> tuple[Sphinx, Path]:
        root = tmp_path / subdir if subdir else tmp_path
        return build_project(root, rst, **kwargs)

    return _build


@pytest.fixture
def build_html(build: BuildProject) -> BuildHtml:
    """Build a one-page HTML project; returns the outdir."""

    def _build_html(rst: str, **kwargs) -> Path:
        _app, out = build(rst, buildername="html", **kwargs)
        return out

    return _build_html
