"""Tests for the rule-based fallback G2P."""

import pytest

from fastthaig2p.fallback import _tltk_syllable_to_ipa, fallback_g2p

NON_SYLLABIC = "\u032f"


@pytest.mark.parametrize(
    ("syl", "ipa"),
    [
        ("siia4", "sia̯˩˩˦"),
        ("suuan4", "sua̯n˩˩˦"),
        ("sUUa4", "sɯa̯˩˩˦"),
    ],
)
def test_long_diphthong_has_single_non_syllabic_mark(syl, ipa):
    assert _tltk_syllable_to_ipa(syl) == ipa


@pytest.mark.parametrize("word", ["สวน", "เสีย", "เสือ"])
def test_fallback_never_doubles_non_syllabic_mark(word):
    assert NON_SYLLABIC * 2 not in fallback_g2p(word)
