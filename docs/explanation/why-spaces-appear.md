# Why the spaces appear

Open a translated Chinese page built with a typical Sphinx setup and you will
eventually find a sentence like this:

```text
即它 <em>为什么</em> 有效
```

The emphasis is there, but so are two gaps. They look like a mistake in the
translation. They are not: they are the visible remains of a workaround, and
the workaround exists because of a rule shared by reStructuredText and
CommonMark.

## The parsing rule

Both markup languages decide whether a delimiter can open or close emphasis
by looking at the characters around it. A delimiter may open emphasis when it
is followed by something that is not whitespace, and it may close when it is
preceded by something that is not whitespace. The details differ slightly
between the two languages, but the intent is the same: `*` is markup only at
a word boundary.

A Chinese or Japanese character is a letter, not whitespace and not
punctuation. In `中文*强调*中文` the first `*` is surrounded by letters on
both sides, so it is not recognised as an opening delimiter, and the
asterisks are printed as they are. The same happens at the end of a sentence,
where `。` is punctuation but the following character may still be a letter.

The workaround is to insert spaces:

```text
中文 *强调* 中文
```

The delimiters now touch whitespace and the markup parses. The cost is that
the spaces are part of the text: they are rendered, and Chinese and Japanese
typography puts no space between characters. The reader sees a gap that the
author never wanted.

## Why translations make it worse

In a monolingual source this happens occasionally. In a translation pipeline
it happens systematically, for two reasons.

First, the English source already contains spaces around its emphasis. A
translator who keeps the surrounding structure naturally keeps the spaces
too, even though the target language does not need them.

Second, Sphinx does not store translated paragraphs as pre-rendered HTML. It
re-parses every `msgstr` with the reStructuredText parser. A translator who
writes `它 *有效* 得很` gets real emphasis, together with the spaces that
made the markup parse. The gap becomes part of the published page.

Translators working in Transifex, Crowdin or a similar platform often cannot
preview the rendered result, and the markup rules are easy to miss. Adding
padding is the safe choice while editing; the page is where it becomes
visible.

## Why Korean is different

Korean separates words with spaces. In `요리를 하는 *동안* 읽는 책`, the two
spaces around the emphasis are word boundaries: `하는`, `동안` and `읽는` are
separate words, and removing the spaces would change the sentence. A rule
that treated every CJK character alike would quietly corrupt Korean pages.

Latin text is in the same position. The space in `中文 *English* 中文` is
desirable: it separates scripts that read differently. Removing it would make
the page worse, not better.

This is why the extension does not ask "is this CJK?" but "is this a writing
system that puts no space between characters?" The answer is yes for Han,
kana and bopomofo, and no for Hangul, Latin and most other scripts.

## The trade-off

There are two broad ways to solve the problem.

One is to change the parser, so that `中文*强调*中文` is recognised without
padding. [markdown-cjk-friendly](https://github.com/tats-u/markdown-cjk-friendly)
does exactly that for CommonMark and its implementations. It fixes the root
cause, but it replaces a core piece of the toolchain and only helps projects
that can adopt the modified parser.

The other is to keep the parser and clean up afterwards. That is what this
extension does. It preserves compatibility with existing sources, catalogs
and translation memory, and it works with both reStructuredText and Markdown.
The price is that a paragraph which never parsed cannot be repaired: if the
source has no spaces at all, there is nothing for the post-processing to
remove.

For translated documentation, where the padding is already present and the
catalogs must keep matching, the second route is the pragmatic one.
