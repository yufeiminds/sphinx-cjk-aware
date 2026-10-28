"""Character classification: is a character written without word spaces?

Chinese and Japanese run characters together, so a space around inline
markup there is an artefact of the markup workaround. Korean separates
words with spaces, so a space next to Hangul is a real word boundary and
must be kept. The distinction is made by script, not by language.
"""

from __future__ import annotations

# Unicode blocks of scripts written without spaces between characters.
# Hangul is deliberately absent: Korean separates words with spaces, so a
# space next to Hangul is a real word boundary and must be kept. A missing
# block here can only leave a space in place — never remove a needed one.
_UNSPACED_BLOCKS = (
    (0x2E80, 0x2EFF),  # CJK Radicals Supplement
    (0x2F00, 0x2FDF),  # Kangxi Radicals
    (0x2FF0, 0x2FFF),  # Ideographic Description Characters
    (0x3000, 0x303F),  # CJK Symbols and Punctuation
    (0x3040, 0x309F),  # Hiragana
    (0x30A0, 0x30FF),  # Katakana
    (0x3100, 0x312F),  # Bopomofo
    (0x3190, 0x31BF),  # Kanbun, Bopomofo Extended
    (0x31C0, 0x31EF),  # CJK Strokes
    (0x31F0, 0x31FF),  # Katakana Phonetic Extensions
    (0x3400, 0x4DBF),  # CJK Unified Ideographs Extension A
    (0x4E00, 0x9FFF),  # CJK Unified Ideographs
    (0xF900, 0xFAFF),  # CJK Compatibility Ideographs
    (0xFE10, 0xFE1F),  # Vertical Forms
    (0xFE30, 0xFE4F),  # CJK Compatibility Forms
    (0xFE50, 0xFE6F),  # Small Form Variants
    (0xFF01, 0xFF60),  # Fullwidth Forms
    (0xFF61, 0xFF9F),  # Halfwidth CJK punctuation and katakana
    (0xFFE0, 0xFFE6),  # Fullwidth Signs
    (0x1B000, 0x1B16F),  # Kana Supplement, Kana Extended-A, Small Kana Ext.
    (0x20000, 0x2FA1F),  # CJK Extensions B-F, Compatibility Supplement
    (0x30000, 0x323AF),  # CJK Extensions G-H
)

# Punctuation shared by those scripts but living outside the blocks above:
# ambiguous-width dashes, ellipses and quotation marks.
_UNSPACED_PUNCTUATION = frozenset("—–―…‥“”‘’·")


def is_unspaced_char(char: str) -> bool:
    """Return whether *char* is written without a space around it.

    Han characters, hiragana, katakana, bopomofo and the punctuation those
    scripts share qualify. Hangul does not — Korean separates words with
    spaces — and neither do Latin, emoji or other scripts.

    >>> is_unspaced_char("中") or is_unspaced_char("あ") or is_unspaced_char("。")
    True
    >>> is_unspaced_char("한") or is_unspaced_char("A") or is_unspaced_char("😀")
    False
    """
    if not char or char.isspace():
        return False
    if char in _UNSPACED_PUNCTUATION:
        return True
    codepoint = ord(char)
    return any(start <= codepoint <= end for start, end in _UNSPACED_BLOCKS)
