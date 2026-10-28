"""Sphinx integration: when to run the doctree pass, and how to register it.

The problem (cf. https://github.com/tats-u/markdown-cjk-friendly)
----------------------------------------------------------------
reStructuredText — like CommonMark, cf. the ``markdown-cjk-friendly``
specification — only recognises inline markup delimiters (``*emphasis*``,
``**strong**``, literals, ...) when they are flanked by whitespace or
punctuation. Chinese and Japanese characters qualify as neither, so
emphasis embedded in that prose has to be padded with spaces to parse at
all::

    即它 *为什么* 有效

Translators add these spaces especially on translation platforms such as
Transifex, where the rendered output cannot be previewed and the markup
rules are not understood — the exact scenario ``markdown-cjk-friendly``
was written for. The spaces then leak into the rendered page as unwanted
gaps between the text and the emphasised span::

    即它 <em>为什么</em> 有效

Chinese and Japanese typography put no space between characters, so the
spaces are artefacts of the markup workaround, not of the prose.

The fix (after https://github.com/seisman/sphinx-cjkspace)
----------------------------------------------------------
Like ``sphinx-cjkspace`` removes newline-induced spaces between CJK
characters after parsing, this extension post-processes the resolved
doctree — at ``doctree-read``, before the navigation snapshots section
titles, and again at ``doctree-resolved``, the last stage before writing
— and deletes the artificial whitespace there. Parsing and the message
catalogs are never touched.

Newline-wrapped source counts as whitespace too, so markup at the start
of a continuation line is glued as well, mirroring sphinx-cjkspace's line
joining.

The ``gettext`` builder is skipped, so ``.pot`` msgids stay verbatim for
translators; literal and math blocks are handled by the pass itself.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from docutils import nodes

from ._doctree import fix_inline_boundaries
from ._version import __version__

if TYPE_CHECKING:
    from sphinx.application import Sphinx


def process_cjk_boundaries(
    app: Sphinx, doctree: nodes.document, docname: str | None = None
) -> None:
    """Strip artificial boundary spaces from one document tree.

    Connected to two events:

    ``doctree-read`` (priority 490, before the toctree collector's 500)
    so the section titles snapshotted for the navigation are already
    stripped, and ``doctree-resolved`` — the last stage before writing —
    so the page itself is final too. Translations are in place by then:
    the ``Locale`` transform re-parses every msgstr during reading, and
    both passes are idempotent.

    The ``gettext`` builder is skipped: message extraction reads
    ``rawsource`` (which this pass never touches), so there is nothing to
    gain there.
    """
    if app.builder.name == "gettext":
        return
    for parent in list(doctree.findall(nodes.Element)):
        fix_inline_boundaries(parent)


def setup(app: Sphinx) -> dict[str, object]:
    """Register the extension with Sphinx."""
    # Before the toctree collector snapshots section titles for the
    # navigation (it connects to doctree-read at the default priority).
    app.connect("doctree-read", process_cjk_boundaries, priority=490)
    app.connect("doctree-resolved", process_cjk_boundaries)
    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
