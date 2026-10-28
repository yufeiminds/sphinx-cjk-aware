# How it works

The extension never touches parsing, sources or message catalogs. It
post-processes the document tree at two points:

- `doctree-read` (priority 490) — before the toctree collector (500)
  snapshots section titles, so headings and the page navigation agree;
- `doctree-resolved` — the last stage before writing, when translations and
  cross-references are final.

Both passes are idempotent, and the work is per-document, so `parallel_read`
and `parallel_write` are safe.

## The seam rule

For every element, adjacent children are inspected. When a `Text` node sits
next to an inline element (emphasis, strong, literal, reference, role, …),
the whitespace run at that seam is dropped if **both** of these are true:

1. the character on the text side of the run is written without word spaces;
2. the first (or last) character the element renders is too.

The edge character is taken from `astext()`, so nested content and elements
that render their own text (links, roles) work naturally. Elements that
render nothing visible — an image without alt text, an inline target — keep
the neighbouring space.

A whitespace-only `Text` node between two elements is blanked when both
edges are unspaced (`**甲** **乙**` → `甲乙`).

## Character classification

Characters are classified by explicit Unicode blocks rather than by East
Asian Width, so the policy is reviewable:

- **Unspaced**: Han (Chinese and Japanese kanji), hiragana, katakana,
  bopomofo, their punctuation and fullwidth forms, plus the ambiguous-width
  marks `—— …… “” ·`.
- **Not unspaced**: Hangul (Korean uses word spaces), Latin and other
  alphabets, wide emoji and symbols.

A missing block in the table can only leave a space in place — it can never
remove a needed one.

## What is skipped

- The `gettext` builder: extraction reads `rawsource`, which this pass never
  changes, so `.pot` msgids stay verbatim.
- `literal_block` (including `parsed-literal`) and `math_block`, where
  whitespace is significant.

## Limitations

- Markup that does not parse at all (`中文*强调*中文`) cannot be recovered by
  post-processing; keep the spaces (or `\ `) so it parses.
- Korean word spacing is intentionally never modified. Emphasising text
  inside a Korean word (`*고찰*할`) cannot be expressed with `*...*` without
  adding a visible space; that is a parsing-level limitation.
