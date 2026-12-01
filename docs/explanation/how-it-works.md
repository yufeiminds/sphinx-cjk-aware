# How it works

The extension has one guiding constraint: it must not change how documents
are parsed. Sources stay valid reStructuredText or Markdown, catalogs stay
untouched, and existing translation memory keeps matching. Everything happens
after parsing, on the document tree that Sphinx is about to render.

## Two passes, two reasons

The pass runs twice during a build.

The first run is at `doctree-read`, with priority 490. The toctree collector
listens at priority 500 and copies section titles into the navigation; by
running just before it, the extension ensures that the heading on the page
and the entry in the sidebar are cleaned from the same text.

The second run is at `doctree-resolved`, the last stage before the writer
turns the tree into HTML, LaTeX or text. Translations have been applied by
then, cross-references are resolved, and the tree is final. Anything the
first pass missed — content introduced by a later transform, for example — is
caught here.

Both passes are idempotent: a seam that has already been cleaned has no
whitespace run left to remove. The work is per document, so parallel reads
and writes are safe.

## The seam rule

The extension walks every element and looks at adjacent children. When a
`Text` node sits next to an inline element — emphasis, strong, literal,
reference, role — it examines the whitespace at the boundary.

The rule is deliberately two-sided. A run is removed only when the character
on the text side and the character at the element's edge both belong to a
writing system that does not use word spaces. That single condition is what
keeps Korean and Latin text intact: if either side is a space-using script,
the seam is left alone.

The edge character comes from `astext()`, so nested content and elements that
render their own text behave naturally. Elements that render nothing visible,
such as an image without alt text or an inline target, keep the neighbouring
space, because there is no visible edge to compare.

A whitespace-only `Text` node caught between two elements is a special case:
removing it entirely would leave an empty node, so it is blanked instead. This
is what makes `**甲** **乙**` render as `甲乙`. The
[specification](../reference/specification.md) lists every handled case with
its source and rendered result.

## Character classification

The character table is explicit rather than heuristic. It lists Unicode
blocks whose scripts are written without inter-character spaces:

- Han characters, including the compatibility ideographs and the
  supplementary-plane extensions;
- hiragana and katakana, including the halfwidth and extended forms;
- bopomofo;
- the punctuation those scripts share: CJK symbols, fullwidth forms, and the
  ambiguous-width marks `—— …… “” ·`.

An earlier version classified characters by East Asian Width and Unicode
category. That was compact, but it swept Hangul in: Hangul is wide and is a
letter, yet Korean uses spaces. The explicit table makes the exclusion
structural rather than a patch, and makes the policy reviewable: a reader can
see exactly which ranges qualify. A missing range can only leave a space in
place; it can never remove a needed one.

## What is skipped

Two things are deliberately left alone.

Literal content — `literal_block`, which includes parsed literals, and math
blocks — is skipped because whitespace there is significant. Changing it
would alter code and formulas.

The `gettext` builder is skipped as well. It extracts messages from
`rawsource`, which this pass never modifies, so there is nothing to gain, and
skipping keeps the intent explicit: the message catalogs are the
translators' domain.

## Limitations

The approach cannot repair markup that never parsed. `中文*强调*中文` is
plain text to the parser; by the time the extension sees the tree, the
asterisks are already text, and there is no emphasis node to clean around.
The source needs at least the padding that makes the markup parse.

Korean word spacing is never modified, which means in-word emphasis — the
case where a Korean word is emphasised partway through, as in `*고찰*할` —
cannot be expressed with `*...*` without adding a visible space. That is a
limit of the markup language, not something a post-processing pass can fix.

## Alternatives and lineage

The design follows
[sphinx-cjkspace](https://github.com/seisman/sphinx-cjkspace), which joins
newline-induced spaces between CJK characters. That is a different problem —
it concerns plain text, not markup — and the two extensions can be used
together.

The alternative approach is parser-level, as in
[markdown-cjk-friendly](https://github.com/tats-u/markdown-cjk-friendly). It
changes the recognition rules themselves, so markup that never parsed works
without padding. It is the more complete fix, at the cost of replacing the
parser and limiting which toolchains can adopt it.
