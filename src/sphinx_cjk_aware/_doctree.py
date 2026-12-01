"""Doctree pass: delete whitespace at text/inline-element seams.

A whitespace run at the seam between a ``Text`` node and a neighbouring
inline element (emphasis, strong, literal, reference, ...) is dropped when
both characters flanking it belong to a script written without word
spaces, as decided by :func:`._charclass.is_unspaced_char`.
"""

from __future__ import annotations

import re

from docutils import nodes

from ._charclass import is_unspaced_char

# Whitespace runs at a Text node's seams. \s matches the fullwidth space
# U+3000 as well as newlines, so a source line wrapped right before
# markup joins too. The optional \x00 is docutils' escape marker: an
# escaped space (``\ ``, common in translated msgstrs so tooling keeps
# it) is stored as NUL + space and is just as artificial a seam space.
_LEADING_WS = re.compile(r"^(?:\x00?\s)+")
_TRAILING_WS = re.compile(r"(?:\x00?\s)+$")

# Parents whose children are left alone: whitespace is significant in
# literal blocks (``.. parsed-literal::`` shares the literal_block class)
# and in math.
_PRESERVE_PARENTS = (nodes.literal_block, nodes.math_block)


def _edge_char(node: nodes.Element, *, last: bool) -> str:
    """First (or last) character that *node* renders.

    ``""`` when the node renders nothing visible (an image without alt
    text, an inline target), which keeps the neighbouring space.
    """
    text = node.astext()
    return text[-1:] if last else text[:1]


def _replace_text(parent: nodes.Element, index: int, raw: str) -> bool:
    """Swap the Text node at ``parent.children[index]`` for one holding *raw*.

    docutils Text nodes are ``str`` subclasses with no mutable data slot,
    so the node has to be replaced rather than edited. ``setup_child``
    keeps the parent/document pointers intact, and assignment is by index
    so identical-content siblings elsewhere in the same parent cannot be
    confused (``index()`` would match them via str equality).
    """
    fresh = nodes.Text(raw)
    parent.setup_child(fresh)
    parent.children[index] = fresh
    return True


def _strip_trailing(parent: nodes.Element, index: int) -> bool:
    """Drop Text node *index*'s trailing whitespace run.

    Fires when the character before the run in the Text node and the
    first character of the element following it are both unspaced.
    """
    raw = str(parent.children[index])
    match = _TRAILING_WS.search(raw)
    if match is None or match.start() == 0:
        # no run, or the node is all whitespace (a middle case handled
        # by _strip_inner_space)
        return False
    if not (
        is_unspaced_char(raw[match.start() - 1])
        and is_unspaced_char(_edge_char(parent.children[index + 1], last=False))
    ):
        return False
    return _replace_text(parent, index, raw[: match.start()])


def _strip_leading(parent: nodes.Element, index: int) -> bool:
    """Drop Text node *index*'s leading whitespace run.

    Fires when the character after the run in the Text node and the last
    character of the element preceding it are both unspaced.
    """
    raw = str(parent.children[index])
    match = _LEADING_WS.match(raw)
    if match is None or match.end() == len(raw):
        return False
    rest = raw[match.end() :]
    if not (
        is_unspaced_char(rest[0])
        and is_unspaced_char(_edge_char(parent.children[index - 1], last=True))
    ):
        return False
    return _replace_text(parent, index, rest)


def _strip_inner_space(parent: nodes.Element) -> None:
    """Blank a whitespace-only Text node caught between two elements.

    ``*甲* *乙*`` needs the middle space to parse, yet renders as
    ``甲乙``: the space is artificial too. Only fires when both elements
    render unspaced text at the seam.
    """
    children = parent.children
    for i in range(1, len(children) - 1):
        node = children[i]
        if not isinstance(node, nodes.Text) or str(node).replace("\x00", "").strip():
            continue
        left, right = children[i - 1], children[i + 1]
        if isinstance(left, nodes.Text) or isinstance(right, nodes.Text):
            continue
        left_unspaced = is_unspaced_char(_edge_char(left, last=True))
        right_unspaced = is_unspaced_char(_edge_char(right, last=False))
        if left_unspaced and right_unspaced:
            _replace_text(parent, i, "")


def _merge_adjacent_text(parent: nodes.Element) -> None:
    """Join adjacent Text children into one node.

    The reStructuredText parser already merges them, but Markdown parsers
    such as MyST keep a soft line break as its own Text node. Joining them
    lets the seam rule see the whole whitespace run; rendering is unchanged
    because the nodes are concatenated anyway.
    """
    children = parent.children
    i = 0
    while i < len(children) - 1:
        left, right = children[i], children[i + 1]
        if isinstance(left, nodes.Text) and isinstance(right, nodes.Text):
            merged = nodes.Text(str(left) + str(right))
            parent.setup_child(merged)
            children[i] = merged
            del children[i + 1]
        else:
            i += 1


def fix_inline_boundaries(parent: nodes.Element) -> None:
    """Strip artificial unspaced-script boundary spaces among children.

    Only seams between a Text node and a neighbouring element are
    considered; parents where whitespace is significant are skipped.
    """
    if isinstance(parent, _PRESERVE_PARENTS):
        return
    _merge_adjacent_text(parent)
    children = parent.children
    for i in range(len(children) - 1):
        left, right = children[i], children[i + 1]
        if isinstance(left, nodes.Text):
            if not isinstance(right, nodes.Text):
                _strip_trailing(parent, i)
        elif isinstance(right, nodes.Text):
            _strip_leading(parent, i + 1)
    _strip_inner_space(parent)
