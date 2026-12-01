# Specification

This page describes the extension exactly as it behaves. It is the reference
for every case the extension handles and every case it deliberately leaves
alone. The paragraphs under “Rendered” are produced by this page's own build,
with `sphinx_cjk_aware` enabled; the code blocks show the source.

## Registration

The extension is imported as `sphinx_cjk_aware` and added to `extensions`:

```python
extensions = ["sphinx_cjk_aware"]
```

It connects to `doctree-read` (priority 490) and `doctree-resolved`, has no
configuration values, and declares `parallel_read_safe` and
`parallel_write_safe`.

## Rule

At a seam between a `Text` node and an adjacent inline element, a whitespace
run is removed when both of the following hold:

- the character on the text side of the run is written without word spaces;
- the first (or last) character the element renders is written without word
  spaces.

A whitespace-only `Text` node between two elements is blanked when both edges
are unspaced.

## Cases

### Emphasis in Chinese

Source:

```markdown
即它 *为什么* 有效。
```

Rendered:

即它 *为什么* 有效。

Without the extension, the same source renders as
`即它 <em>为什么</em> 有效。`.

### Emphasis in Japanese

Source:

```markdown
これは *重要* です。
```

Rendered:

これは *重要* です。

### Strong emphasis

Source:

```markdown
都兼具 **实践表达** 与 **概念把握**。
```

Rendered:

都兼具 **实践表达** 与 **概念把握**。

### Closing before a CJK character

Source:

```markdown
句子 **粗体** 中文。
```

Rendered:

句子 **粗体** 中文。

### Space after a full stop

Source:

```markdown
英文。 **粗体** 结尾。
```

Rendered:

英文。 **粗体** 结尾。

### Emphasis ending on punctuation

Source:

```markdown
**这些星号。** 都是因为这个句子。
```

Rendered:

**这些星号。** 都是因为这个句子。

### Fullwidth parenthesis

Source:

```markdown
句子 **粗体** （注）结尾。
```

Rendered:

句子 **粗体** （注）结尾。

### Space-only text between spans

Source:

```markdown
**甲** **乙** 并列。
```

Rendered:

**甲** **乙** 并列。

### Text between spans

Source:

```markdown
**甲** 和 **乙** 并列。
```

Rendered:

**甲** 和 **乙** 并列。

### Em dash and ellipsis

Source:

```markdown
它 *行之有效* —— 无论用户。
```

Rendered:

它 *行之有效* —— 无论用户。

Only the space before the dash is a markup seam; the space after it belongs
to the prose and stays.

### Inline literals and roles

Source:

```markdown
这是 `内嵌代码` 示例。
```

Rendered:

这是 `内嵌代码` 示例。

### References and links

Source:

```markdown
即它 [链接](#rule) 有效。
```

Rendered:

即它 [链接](#rule) 有效。

### Section titles

Source:

```markdown
#### 小节 *强调* 标题
```

Rendered:

#### 小节 *强调* 标题

The heading above is glued, and the navigation copy is produced from the same cleaned title.

## Whitespace forms

### Wrapped source lines

A newline before the markup counts as whitespace.

Source:

```markdown
这是一个很长的句子，在行末换行
*紧接着强调* 然后继续。
```

Rendered:

这是一个很长的句子，在行末换行
*紧接着强调* 然后继续。

### Fullwidth space

U+3000 is treated as whitespace. The source form below parses in
reStructuredText and in translated `msgstr` content; the rendered result is
the same as for an ASCII space.

```rst
即它　*为什么*　有效。
```

### Runs of spaces

The whole run is removed, not just one space.

Source:

```markdown
即它  *为什么*  有效。
```

Rendered:

即它  *为什么*  有效。

### Escaped spaces

An escaped space (`\ `) is stored NUL-escaped by docutils. It is removed at a
seam like any other whitespace. This form appears in translated
reStructuredText catalogs, not in Markdown sources.

## Left alone

### Korean

Source:

```markdown
요리를 하는 *동안* 읽는 책이 아닙니다.
```

Rendered:

요리를 하는 *동안* 읽는 책이 아닙니다.

Hangul separates words with spaces, so both spaces stay.

### English and other Latin-script prose

Source:

```markdown
It works *well* today.
```

Rendered:

It works *well* today.

### The CJK↔Latin space

Source:

```markdown
中文 *English* 中文。
```

Rendered:

中文 *English* 中文。

### Wide emoji

Source:

```markdown
句子 😀 *强调* 😀 结尾。
```

Rendered:

句子 😀 *强调* 😀 结尾。

### European accented letters

Source:

```markdown
Déjà *强调* déjà。
```

Rendered:

Déjà *强调* déjà。

### Literal content

`code-block`, `parsed-literal`, doctest blocks and math are not modified;
whitespace is significant there.

### Plain-text spaces

Spaces that are not adjacent to inline markup are not touched.

Source:

```markdown
这是 （注） 说明。
```

Rendered:

这是 （注） 说明。
