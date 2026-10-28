# Contributing

## Development environment

This project uses [uv](https://docs.astral.sh/uv/) for environments and
dependency management, and [ruff](https://docs.astral.sh/ruff/) for linting
and formatting.

```bash
uv sync --all-extras
pre-commit install        # optional: run ruff on every commit
```

## Everyday commands

```bash
uv run pytest --cov                    # tests and coverage
uv run ruff check .                    # lint
uv run ruff format .                   # format
uv run sphinx-build -W -b html docs docs/_build/html   # documentation
```

## Tests

The suite builds small Sphinx projects in temporary directories: character
classification, the doctree pass, rendered HTML, `.pot` extraction (compared
byte-for-byte with an extension-less build), and a translation round-trip
with a compiled `.mo` catalog. Korean spacing and literal blocks are covered
explicitly because they must not change.

## Releasing

1. Bump `version` in `pyproject.toml` and `src/sphinx_cjk_aware/__init__.py`,
   and add an entry to `CHANGELOG.md`.
2. Commit, then tag: `git tag -s v0.1.0 && git push --tags`.
3. Create a GitHub Release for the tag. The `Release` workflow builds the
   distributions, checks that the tag matches the version, and publishes to
   PyPI.

Publishing uses [Trusted Publishing](https://docs.pypi.org/trusted-publishers/)
— no API token is stored anywhere. Configure it once on PyPI with:

| Field | Value |
|---|---|
| Owner | `yufeiminds` |
| Repository | `sphinx-cjk-aware` |
| Workflow | `release.yml` |
| Environment | `pypi` |

The workflow's `publish` job requests `id-token: write` and uses
`pypa/gh-action-pypi-publish`, which exchanges that OIDC token for a
short-lived PyPI credential.
