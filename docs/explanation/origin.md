# Why this extension exists

## A translation problem

The Diátaxis framework is translated into Chinese and other languages in the
[diataxis-documentation-framework](https://github.com/evildmp/diataxis-documentation-framework)
repository. While working on that translation, a small but persistent defect
kept appearing in the rendered pages: words that were meant to stand out sat
inside visible spaces. A sentence that should read `即它<em>为什么</em>有效`
instead read `即它 <em>为什么</em> 有效`.

The cause was not the translation itself, but the way the markup is written.
reStructuredText and CommonMark only recognise emphasis when the `*`
delimiters touch whitespace or punctuation. A Chinese or Japanese character
is neither, so `中文*强调*中文` stays literal asterisks. To make the markup
work, the translator adds spaces around it — and Sphinx then renders those
spaces along with the emphasis. The page is technically correct and
typographically wrong at the same time.

## From workaround to extension

The first attempts were manual: edit a translated paragraph, rebuild, look at
the page, repeat. That does not scale. The translation has dozens of
paragraphs, several target languages, and every new translation reintroduces
the same padding. It also puts the burden on translators, who often work in
Transifex and cannot see the rendered result at all.

The idea that became this package follows
[sphinx-cjkspace](https://github.com/seisman/sphinx-cjkspace): leave the
parser alone, and clean the document tree at the end of the build. That keeps
the source readable, the catalogs unchanged, and the fix in one place.

The original work landed in the Diátaxis repository as
[pull request #174](https://github.com/evildmp/diataxis-documentation-framework/pull/174).
During review, Daniele Procida pointed at a Korean sentence — `하는 *동안*
읽는` — where the spaces around the emphasis are real word boundaries. A rule
that removed every "CJK" space would have broken Korean. That comment shaped
the character model used here: the extension classifies writing systems, not
languages, and leaves Hangul alone.

## What it is, and what it is not

It is a small post-processing pass: two hooks, a table of Unicode blocks, and
a rule about the seam between text and inline markup. It is not a parser
change, not a general CJK line-breaking tool, and not a translation service.
The sources and catalogs stay exactly as their authors wrote them; only the
rendered page changes.

Because the extension works on the document tree rather than on HTML, the
same behaviour applies to every builder, and the same rules hold for
reStructuredText and Markdown sources. The cost is a deliberately narrow
scope: markup that never parsed cannot be repaired afterwards, and spaces
that are genuinely part of the prose are never removed.

## Further reading

- [Why the spaces appear](why-spaces-appear.md) — the parsing rule in detail
- [How it works](how-it-works.md) — the design and its trade-offs
- [Specification](../reference/specification.md) — every handled case
