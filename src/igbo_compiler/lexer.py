"""Lexical analyzer for Igbo (Part 3 — Student 2).

Prototype: splits on whitespace/punctuation, validates each word against the
lexicon, and suggests corrections by edit distance.  TODO for Part 3:
  * replace the regex scanner with the hand-coded minimised DFA from Part 2
  * report line/column positions
  * corpus statistics (token counts per class, type/token ratio)
"""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path

from .normalize import lookup_key, nfc

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

# A "word" = letters plus combining marks (tone marks, dot below) and hyphen (ga-)
WORD_RE = re.compile(r"[^\W\d_](?:[^\W\d_]|[̀-ͯ]|-)*", re.UNICODE)
PUNCT_RE = re.compile(r"[.?!,]")


@dataclass
class Token:
    lexeme: str
    kind: str            # POS tag from lexicon, PUNCT, or UNKNOWN
    gloss: str = ""
    features: dict = field(default_factory=dict)
    position: int = 0


@dataclass
class LexError:
    lexeme: str
    position: int
    suggestions: list[str]

    def __str__(self) -> str:
        hint = f" — did you mean: {', '.join(self.suggestions)}?" if self.suggestions else ""
        return f"Lexical error at position {self.position}: unknown word '{self.lexeme}'{hint}"


def load_lexicon(path: Path = DATA_DIR / "lexicon.csv") -> dict[str, dict]:
    lexicon: dict[str, dict] = {}
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            feats = dict(
                kv.split("=", 1) for kv in (row.get("features") or "").split(";") if "=" in kv
            )
            lexicon[lookup_key(row["form"])] = {
                "form": nfc(row["form"]),
                "pos": row["pos"],
                "gloss": row["gloss"],
                "features": feats,
            }
    return lexicon


def levenshtein(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def suggest(word: str, lexicon: dict[str, dict], max_dist: int = 2, k: int = 3) -> list[str]:
    key = lookup_key(word)
    scored = sorted((levenshtein(key, cand), cand) for cand in lexicon)
    return [lexicon[c]["form"] for d, c in scored if d <= max_dist][:k]


def tokenize(sentence: str, lexicon: dict[str, dict] | None = None):
    """Return (tokens, errors)."""
    lexicon = lexicon if lexicon is not None else load_lexicon()
    text = nfc(sentence)
    tokens: list[Token] = []
    errors: list[LexError] = []
    pos = 0
    for m in re.finditer(rf"{WORD_RE.pattern}|{PUNCT_RE.pattern}", text):
        pos += 1
        lexeme = m.group()
        if PUNCT_RE.fullmatch(lexeme):
            tokens.append(Token(lexeme, "PUNCT", position=pos))
            continue
        entry = lexicon.get(lookup_key(lexeme))
        if entry:
            tokens.append(Token(lexeme, entry["pos"], entry["gloss"], entry["features"], pos))
        else:
            tokens.append(Token(lexeme, "UNKNOWN", position=pos))
            errors.append(LexError(lexeme, pos, suggest(lexeme, lexicon)))
    return tokens, errors


def token_table(tokens: list[Token]) -> str:
    rows = [f"{'#':>3}  {'LEXEME':<15} {'CLASS':<10} GLOSS"]
    rows += [f"{t.position:>3}  {t.lexeme:<15} {t.kind:<10} {t.gloss}" for t in tokens]
    return "\n".join(rows)
