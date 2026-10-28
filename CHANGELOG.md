# Changelog

All notable changes to this project are documented here. The format is based
on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

### Added

- Sphinx extension `sphinx_cjk_aware` that removes artificial spaces around
  inline markup in Chinese and Japanese text.
- Script-based character classification: Han, kana, bopomofo and their
  punctuation are treated as unspaced; Hangul, Latin, emoji and other scripts
  are not, so Korean word spacing is preserved.
- Handling for newline-wrapped source, fullwidth space (U+3000), runs of
  spaces and NUL-escaped spaces (`\ `).
- Passes at `doctree-read` (before navigation snapshotting) and
  `doctree-resolved` (final stage); the `gettext` builder and literal/math
  blocks are skipped.
- Test suite covering character classes, the doctree pass, rendered HTML,
  `.pot` extraction and a compiled-catalog translation round-trip.

[0.1.0]: https://github.com/yufeiminds/sphinx-cjk-aware/releases/tag/v0.1.0
