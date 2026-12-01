# How to apply the extension to translated documentation

A translated Sphinx site often looks almost right: the text is translated,
the structure is intact, and yet emphasis sits inside visible gaps. The gaps
come from the padding that made the markup parse in the catalog. This guide
takes a translated project from that state to a clean page.

1. Add the extension to `conf.py` if it is not there:

   ```python
   extensions = ["sphinx_cjk_aware"]
   ```

2. Keep the padding spaces in the `msgstr` of any translated paragraph that
   contains emphasis. Sphinx re-parses each `msgstr`, and those spaces are
   what make the markup parse; the extension removes them after parsing.

3. Build the translated site:

   ```bash
   sphinx-build -E -b html -D language=zh_CN . _build/html
   ```

4. Confirm the result in the translated page:

   ```bash
   grep -o '即它<em>为什么</em>有效' _build/html/index.html
   ```

   Expected output:

   ```text
   即它<em>为什么</em>有效
   ```

If a paragraph renders literal asterisks, the markup did not parse; see
[Why the spaces appear](../explanation/why-spaces-appear.md).

See also: [Specification](../reference/specification.md),
[Compatibility](../reference/compatibility.md).
