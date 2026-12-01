# How to verify the spaces were removed from a build

Use this guide when you want evidence, rather than an impression, that a
build is clean. It works on any HTML output produced with the extension
enabled.

1. Build the pages with the extension enabled:

   ```bash
   sphinx-build -E -b html . _build/html
   ```

2. Check that the seam is glued:

   ```bash
   grep -o '即它<em>为什么</em>有效' _build/html/index.html
   ```

   Expected output:

   ```text
   即它<em>为什么</em>有效
   ```

3. Check that no padding remains:

   ```bash
   grep -o '即它 <em>' _build/html/index.html
   ```

   Expected output: no output.

4. Check a Korean page, where the spaces must remain:

   ```bash
   grep -o '요리를 하는 <em>동안</em> 읽는' _build/html/index.html
   ```

   Expected output:

   ```text
   요리를 하는 <em>동안</em> 읽는
   ```
