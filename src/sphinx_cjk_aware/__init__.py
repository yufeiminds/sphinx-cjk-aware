"""CJK-aware inline spacing for Sphinx.

The extension removes the artificial spaces around inline markup in
Chinese and Japanese text. See :mod:`sphinx_cjk_aware._extension` for the
rationale and the project README for usage.
"""

from ._charclass import is_unspaced_char
from ._doctree import fix_inline_boundaries
from ._extension import setup
from ._version import __version__

__all__ = [
    "__version__",
    "fix_inline_boundaries",
    "is_unspaced_char",
    "setup",
]
