"""Automated corpus test: every sentence in data/corpus.csv must get the
expected verdict.  Until the parser/semantics exist, only lexical errors are
checked; other stages are skipped automatically."""
import csv
from pathlib import Path

import pytest

from igbo_compiler import parser
from igbo_compiler.lexer import load_lexicon, tokenize
from igbo_compiler.normalize import lookup_key, nfc

CORPUS = Path(__file__).resolve().parents[1] / "data" / "corpus.csv"
LEXICON = load_lexicon()

with open(CORPUS, encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))


@pytest.mark.parametrize("row", ROWS, ids=[r["id"] for r in ROWS])
def test_sentence(row):
    tokens, lex_errors = tokenize(row["sentence"], LEXICON)
    if row["error_type"] == "lexical":
        assert lex_errors, f"expected a lexical error in: {row['sentence']}"
        return
    assert not lex_errors, [str(e) for e in lex_errors]
    try:
        tree, syn_errors = parser.parse(tokens)
    except NotImplementedError:
        pytest.skip("parser not implemented yet")
    if row["expected"] == "valid":
        assert tree is not None and not syn_errors
    elif row["error_type"] == "syntax":
        assert syn_errors


def test_tone_marks_are_optional():
    assert lookup_key("ụ̀lọ̀") == lookup_key("ụlọ") == "ụlọ"


def test_nfc_is_applied():
    decomposed = "ụlọ"          # u + dot below, o + dot below
    assert nfc(decomposed) == "ụlọ"


def test_suggestion_for_misspelling():
    _, errors = tokenize("nwanyi", LEXICON)
    assert errors and "nwaanyị" in errors[0].suggestions
