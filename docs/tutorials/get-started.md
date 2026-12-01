# Get started with sphinx-cjk-aware

In this tutorial we will build a one-page Sphinx site, write a Chinese
sentence with an emphasised word, and end up with a page where the emphasis
is glued to the surrounding text. Then we will repeat the exercise with a
Korean sentence and see the opposite result: the spaces stay. The whole thing
takes a few minutes and needs nothing but Python and Sphinx.

## Create a project

We start with an empty directory and a virtual environment. Install Sphinx
and the extension into it:

```bash
mkdir cjk-demo
cd cjk-demo
python -m venv .venv
source .venv/bin/activate
python -m pip install "sphinx>=8" sphinx-cjk-aware
```

Two files are enough for a Sphinx site. Create `conf.py`:

```python
project = "cjk-demo"
```

Create `index.rst`. The sentence uses the padding that makes the emphasis
parse — one space on each side:

```rst
Demo
====

即它 *为什么* 有效。
```

## Build the page

```bash
sphinx-build -b html . _build/html
```

Open `_build/html/index.html`. The sentence has a gap on each side of the
emphasis:

```html
<p>即它 <em>为什么</em> 有效。</p>
```

That is the workaround showing through. reStructuredText only recognises
`*...*` when it is surrounded by whitespace, so the spaces are doing real
work — and then being rendered.

## Enable the extension

Add one line to `conf.py`:

```python
extensions = ["sphinx_cjk_aware"]
```

Build again, forcing a fresh read of the sources:

```bash
sphinx-build -E -b html . _build/html
```

The same sentence now renders without gaps:

```html
<p>即它<em>为什么</em>有效。</p>
```

The source did not change. The extension removed the padding after parsing,
when it was safe to do so.

## Check the boundary

Now replace the sentence with a Korean one and rebuild:

```rst
Demo
====

요리를 하는 *동안* 읽는 책이 아닙니다.
```

The page keeps both spaces:

```html
<p>요리를 하는 <em>동안</em> 읽는 책이 아닙니다.</p>
```

Korean separates words with spaces, so the spaces around the emphasis are
part of the sentence. The extension recognised that and left them alone.

## Where to next

The tutorial ends here: you have a page that renders Chinese the way a
Chinese reader expects, and a Korean sentence that still reads correctly.
From here, jump to the task you actually need:

- Apply the extension to translated documentation: [How to apply the extension to translated documentation](../how-to-guides/translations.md)
- Look up every handled case: [Specification](../reference/specification.md)
- Understand the parsing problem: [Why the spaces appear](../explanation/why-spaces-appear.md)
