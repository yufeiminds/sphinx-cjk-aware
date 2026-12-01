"""Unit tests for the doctree pass itself (no Sphinx build).

Pins the contract of ``fix_inline_boundaries``: seams glue, non-unspaced
seams stay, parent pointers survive the Text replacement, and the pass is
idempotent (``doctree-resolved`` may fire more than once per document).
"""

from __future__ import annotations

from docutils import nodes

from sphinx_cjk_aware import fix_inline_boundaries


def _paragraph(*parts) -> nodes.paragraph:
    para = nodes.paragraph()
    for part in parts:
        para += part
    return para


def test_both_seams_glue() -> None:
    para = _paragraph(
        nodes.Text("即它 "),
        nodes.emphasis("为什么", "为什么"),
        nodes.Text(" 有效。"),
    )

    fix_inline_boundaries(para)

    assert para.astext() == "即它为什么有效。"
    assert [child.astext() for child in para.children] == ["即它", "为什么", "有效。"]
    # Replaced Text nodes keep their parent pointer.
    assert all(child.parent is para for child in para.children)


def test_non_unspaced_seams_are_kept() -> None:
    para = _paragraph(
        nodes.Text("中文 "),
        nodes.emphasis("English", "English"),
        nodes.Text(" 中文。"),
    )

    fix_inline_boundaries(para)

    assert para.astext() == "中文 English 中文。"


def test_korean_seams_are_kept() -> None:
    para = _paragraph(
        nodes.Text("하는 "),
        nodes.emphasis("동안", "동안"),
        nodes.Text(" 읽는"),
    )

    fix_inline_boundaries(para)

    assert para.astext() == "하는 동안 읽는"


def test_literal_block_parent_is_skipped() -> None:
    block = nodes.literal_block()
    block += nodes.Text("即它 ")
    block += nodes.emphasis("为什么", "为什么")

    fix_inline_boundaries(block)

    assert block.astext() == "即它 为什么"


def test_whitespace_only_text_between_elements() -> None:
    para = _paragraph(
        nodes.strong("甲", "甲"),
        nodes.Text(" "),
        nodes.strong("乙", "乙"),
    )

    fix_inline_boundaries(para)

    assert str(para[1]) == ""
    assert para.astext() == "甲乙"


def test_idempotent() -> None:
    para = _paragraph(
        nodes.Text("即它 "),
        nodes.emphasis("为什么", "为什么"),
        nodes.Text(" 有效。"),
    )

    fix_inline_boundaries(para)
    first = para.astext()
    fix_inline_boundaries(para)

    assert para.astext() == first == "即它为什么有效。"


def test_no_trailing_run_is_a_noop() -> None:
    para = _paragraph(nodes.Text("即它"), nodes.emphasis("为什么", "为什么"))

    fix_inline_boundaries(para)

    assert para.astext() == "即它为什么"
    assert str(para[0]) == "即它"


def test_text_siblings_from_a_softbreak_are_merged() -> None:
    # Markdown parsers (MyST) keep a soft line break as its own Text node;
    # the pass joins adjacent Text nodes so the run is seen as one seam.
    para = _paragraph(
        nodes.Text("这是一个很长的句子，在行末换行"),
        nodes.Text("\n"),
        nodes.emphasis("紧接着强调", "紧接着强调"),
        nodes.Text(" 然后继续。"),
    )

    fix_inline_boundaries(para)

    assert para.astext() == "这是一个很长的句子，在行末换行紧接着强调然后继续。"


def test_text_siblings_on_the_closing_side_are_merged() -> None:
    para = _paragraph(
        nodes.Text("它 "),
        nodes.emphasis("行之有效", "行之有效"),
        nodes.Text("\n"),
        nodes.Text("无论用户。"),
    )

    fix_inline_boundaries(para)

    assert para.astext() == "它行之有效无论用户。"
