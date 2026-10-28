# sphinx-cjk-aware

**CJK-aware inline spacing for Sphinx.** Removes the spaces that inline markup
needs in order to parse in Chinese and Japanese text, but that those
typographies do not want to show. Korean is left alone: its spaces are word
boundaries.

## Installation

```bash
uv add --dev sphinx-cjk-aware
# or
pip install sphinx-cjk-aware
```

## Usage

```python
# conf.py
extensions = [
    # ...
    "sphinx_cjk_aware",
]
```

There is nothing to configure.

## The problem

reStructuredText — like CommonMark, cf.
[markdown-cjk-friendly](https://github.com/tats-u/markdown-cjk-friendly) —
recognises inline markup only when its delimiters sit next to whitespace or
punctuation. Chinese and Japanese characters count as neither, so emphasis
has to be padded to parse:

```rst
即它 *为什么* 有效        →  即它 <em>为什么</em> 有效
```

The padding then shows on the page. Translations hit the same thing in a
subtler way: Sphinx re-parses every `msgstr`, so `*...*` in a catalog becomes
real emphasis — together with the spaces that made it recognisable.

This page runs the extension itself, so the next paragraph is written as
`即它 *为什么* 有效。` and renders glued:

> 即它 *为什么* 有效。

## Handled cases

```{toctree}
:maxdepth: 1

behaviour
how-it-works
```

## Links

- [Source code](https://github.com/yufeiminds/sphinx-cjk-aware)
- [Issue tracker](https://github.com/yufeiminds/sphinx-cjk-aware/issues)
- [Changelog](https://github.com/yufeiminds/sphinx-cjk-aware/blob/main/CHANGELOG.md)
