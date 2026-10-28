"""Sphinx configuration for the sphinx-cjk-aware documentation."""

project = "sphinx-cjk-aware"
author = "Yufei Li"
copyright = "2026, Yufei Li"

extensions = [
    "myst_parser",
    "sphinx_cjk_aware",
]

html_theme = "furo"
html_title = "sphinx-cjk-aware"

exclude_patterns = ["_build"]

myst_enable_extensions = ["colon_fence", "deflist"]
