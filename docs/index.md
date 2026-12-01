# sphinx-cjk-aware

Translating documentation into Chinese or Japanese runs into a small but
stubborn problem: the markup that makes a word bold or italic only works when
it is padded with spaces, and those spaces then show up on the finished page.
`sphinx-cjk-aware` removes them after parsing, leaving sources and translation
catalogs exactly as their authors wrote them.

It is a Sphinx extension for Chinese and Japanese documentation. Korean is
left as written, because its spaces are word boundaries. The story behind it —
the Diátaxis translation, and the review that changed the design — is in
[Why this extension exists](explanation/origin.md).

## Start by need

| I want to… | Read |
| --- | --- |
| build a small page and see the extension work | [Tutorials](tutorials/index.md) |
| apply it to an existing or translated project | [How-to guides](how-to-guides/index.md) |
| look up the exact behaviour | [Reference](reference/index.md) |
| understand why the spaces appear | [Explanation](explanation/index.md) |

## Project

- [Source code](https://github.com/yufeiminds/sphinx-cjk-aware)
- [Issue tracker](https://github.com/yufeiminds/sphinx-cjk-aware/issues)
- [Changelog](https://github.com/yufeiminds/sphinx-cjk-aware/blob/main/CHANGELOG.md)

```{toctree}
:hidden:
:maxdepth: 2

tutorials/index
how-to-guides/index
reference/index
explanation/index
```
