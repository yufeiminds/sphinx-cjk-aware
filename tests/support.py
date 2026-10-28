"""Helpers shared by the test suite: tiny Sphinx projects and .mo catalogs."""

from __future__ import annotations

import struct
from collections.abc import Iterable
from pathlib import Path

from sphinx.application import Sphinx
from sphinx.locale import translators as _sphinx_translators

CONF_TEMPLATE = """\
extensions = {extensions!r}
project = "sphinx-cjk-aware"
author = "Test Suite"
language = {language!r}
master_doc = "index"
exclude_patterns = []
{extra}
"""


def build_project(
    root: Path,
    rst: str,
    *,
    language: str = "en",
    buildername: str = "html",
    extra_conf: str = "",
    extra_files: dict[str, bytes | str] | None = None,
    extensions: Iterable[str] = ("sphinx_cjk_aware",),
) -> tuple[Sphinx, Path]:
    """Build a one-page Sphinx project from *rst*; return ``(app, outdir)``.

    ``extra_conf`` appends raw configuration (locale dirs, gettext options,
    ...), and ``extra_files`` maps paths relative to the source directory to
    their contents (used to install translation catalogs).
    """
    # Sphinx caches loaded catalogs in a process-wide dict keyed by text
    # domain, merging later catalogs as fallbacks. Without a reset, a build
    # would see msgstrs from an earlier test's project (same domain name).
    _sphinx_translators.clear()

    src = root / "src"
    out = root / "out"
    doctree = root / "doctrees"

    src.mkdir(parents=True)
    (src / "conf.py").write_text(
        CONF_TEMPLATE.format(
            extensions=list(extensions),
            language=language,
            extra=extra_conf,
        ),
        encoding="utf-8",
    )
    (src / "index.rst").write_text(rst, encoding="utf-8")
    for rel, content in (extra_files or {}).items():
        path = src / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, str):
            path.write_text(content, encoding="utf-8")
        else:
            path.write_bytes(content)

    app = Sphinx(
        srcdir=str(src),
        confdir=str(src),
        outdir=str(out),
        doctreedir=str(doctree),
        buildername=buildername,
        freshenv=True,
    )
    app.build()
    return app, out


def write_mo(catalog: dict[str, str]) -> bytes:
    """Compile a minimal GNU .mo file (no plurals, no context).

    Sphinx loads translations through Python's ``gettext``, which reads
    only compiled ``.mo`` files; this emits the standard layout — header,
    original-string table, translation-string table, then the strings.
    A metadata header entry (msgid ``""``) declares the UTF-8 charset,
    without which gettext would decode the catalog as ASCII.
    """
    catalog = {
        "": (
            "MIME-Version: 1.0\n"
            "Content-Type: text/plain; charset=UTF-8\n"
            "Content-Transfer-Encoding: 8bit\n"
        ),
        **catalog,
    }
    entries = sorted(catalog.items())
    ids = b""
    strs = b""
    offsets = []
    for msgid, msgstr in entries:
        msgid_b = msgid.encode()
        msgstr_b = msgstr.encode()
        offsets.append((len(ids), len(msgid_b), len(strs), len(msgstr_b)))
        ids += msgid_b + b"\x00"
        strs += msgstr_b + b"\x00"
    n = len(entries)
    keystart = 7 * 4 + 16 * n
    valuestart = keystart + len(ids)
    orig_table = b"".join(
        struct.pack("<ii", length, keystart + offset)
        for offset, length, _, _ in offsets
    )
    trans_table = b"".join(
        struct.pack("<ii", length, valuestart + offset)
        for _, _, offset, length in offsets
    )
    header = struct.pack(
        "<Iiiiiii",
        0x950412DE,  # magic
        0,  # version
        n,  # number of entries
        7 * 4,  # offset of the original-string table
        7 * 4 + 8 * n,  # offset of the translation-string table
        0,  # hash table size (unused)
        0,  # hash table offset (unused)
    )
    return header + orig_table + trans_table + ids + strs
