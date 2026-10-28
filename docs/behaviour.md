# Handled cases

The rule is always the same. At a seam between a text node and an adjacent
inline element, the whitespace is removed when both the text-side character
and the first (or last) character rendered by the element belong to a script
written without word spaces.

## Chinese and Japanese

| Situation | Source (or `msgstr`) | Renders as |
|---|---|---|
| Emphasis in Chinese | `即它 *为什么* 有效。` | `即它<em>为什么</em>有效。` |
| Emphasis in Japanese | `これは *重要* です。` | `これは<em>重要</em>です。` |
| Strong emphasis | `都兼具 **实践表达** 与 **概念把握**。` | `都兼具<strong>实践表达</strong>与<strong>概念把握</strong>。` |
| Closing before a CJK character | `句子 **粗体** 中文。` | `句子<strong>粗体</strong>中文。` |
| Space after a full stop | `英文。 **粗体** 结尾。` | `英文。<strong>粗体</strong>结尾。` |
| Emphasis ending on punctuation | `**这些星号。** 都是因为这个句子。` | `<strong>这些星号。</strong>都是因为这个句子。` |
| Fullwidth parenthesis | `句子 **粗体** （注）结尾。` | `句子<strong>粗体</strong>（注）结尾。` |
| Space-only text between spans | `**甲** **乙** 并列。` | `<strong>甲</strong><strong>乙</strong>并列。` |
| Text between spans | `**甲** 和 **乙** 并列。` | `<strong>甲</strong>和<strong>乙</strong>并列。` |
| Em dash / ellipsis | `它 *行之有效* —— 无论用户。` | `它<em>行之有效</em>—— 无论用户。` |
| Inline literals and roles | `这是 ``内嵌代码`` 示例。` | `这是<code>内嵌代码</code>示例。` |
| References and links | `即它 `链接`_ 有效。` | `即它<a …>链接</a>有效。` |
| Section titles | `小节 *强调* 标题` | heading and navigation both glued |

## Whitespace forms

- **Wrapped source lines** — markup at the start of a continuation line joins:
  the newline counts as whitespace, as in `sphinx-cjkspace`.
- **Fullwidth space (U+3000)** — treated as whitespace.
- **Runs of spaces** — the whole run is removed, not just one space.
- **Escaped spaces (`\ `)** — stored NUL-escaped by docutils, still removed at
  a seam.

## Left alone

- **Korean** — `요리를 하는 *동안* 읽는 책` keeps its spaces: Hangul
  separates words.
- **English and other Latin-script prose** — `It works *well* today.`
- **The CJK↔Latin space** — `中文 *English* 中文` and
  `配置 :code:`Python` 的环境` keep it; this is desirable typography.
- **Wide emoji** — `句子 😀 *强调* 😀 结尾`.
- **European accented letters** — `Déjà *强调* déjà`.
- **Literal content** — `code-block`, `parsed-literal`, doctest blocks and
  math.
- **Plain-text spaces** not adjacent to inline markup — `这是 （注） 说明`.
- **The plain-text part of a dash** — only the markup seam is removed; the
  space after `——` belongs to the prose.
