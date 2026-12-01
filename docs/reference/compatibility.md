# Compatibility

## Requirements

The extension is tested against the versions this table lists. Older releases
may work, but they are not part of the test matrix.

| Component | Version |
| --- | --- |
| Sphinx | 8.0 or later |
| docutils | 0.20 to 0.22 |
| Python | 3.11 or later |

## Builders

The pass runs on the document tree, so it applies to every builder except
`gettext` — HTML, LaTeX, text, EPUB and the rest.

## Message catalogs

The `gettext` builder is skipped. `.pot` msgids are unchanged, and
translations keep matching.

## Configuration

The extension has no configuration values. Adding `sphinx_cjk_aware` to
`extensions` is the whole setup.

## Parallel builds

The extension declares `parallel_read_safe` and `parallel_write_safe`.
