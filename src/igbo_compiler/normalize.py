"""Unicode normalisation for Igbo text.

Igbo uses dotted vowels (ị ọ ụ), ṅ, and optional tone marks
(grave = low, acute = high, macron = downstep).  A dotted vowel carrying a
tone mark (e.g. ị̀) has no precomposed code point, so even after NFC it is a
base letter followed by combining marks.  The lexer therefore works on
NFC text, and lexicon lookups use a tone-stripped key.
"""
import unicodedata

# Combining marks that encode TONE (not the dot below, which is part of the letter)
TONE_MARKS = {
    "̀",  # combining grave  -> low tone
    "́",  # combining acute  -> high tone
    "̄",  # combining macron -> downstep
}


def nfc(text: str) -> str:
    """Canonical composition (required by the project brief)."""
    return unicodedata.normalize("NFC", text)


def strip_tones(text: str) -> str:
    """Remove tone marks but keep dots below (ị ọ ụ) and ṅ."""
    decomposed = unicodedata.normalize("NFD", text)
    kept = "".join(ch for ch in decomposed if ch not in TONE_MARKS)
    return unicodedata.normalize("NFC", kept)


def lookup_key(word: str) -> str:
    """Key used to match a surface word against the lexicon."""
    return strip_tones(nfc(word)).lower()
