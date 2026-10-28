"""Package-level checks: metadata, exports and docstring examples."""

from __future__ import annotations

import doctest
from importlib.metadata import version

import sphinx_cjk_aware
from sphinx_cjk_aware import _charclass


def test_version_matches_metadata() -> None:
    assert sphinx_cjk_aware.__version__ == version("sphinx-cjk-aware")


def test_public_api() -> None:
    assert callable(sphinx_cjk_aware.is_unspaced_char)
    assert callable(sphinx_cjk_aware.fix_inline_boundaries)
    assert callable(sphinx_cjk_aware.setup)


def test_docstring_examples() -> None:
    result = doctest.testmod(_charclass, verbose=False)
    assert result.failed == 0
    assert result.attempted > 0
