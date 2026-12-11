# Igbo Mini-Compiler

**Compiler Construction — Fall 2026 (Set A) — Group Project**

A mini-compiler for **Igbo** (Asụsụ Igbo) that checks whether words are valid
(lexical analysis), whether sentences are grammatical (syntax analysis) and whether
they make sense (semantic analysis), and outputs a parse tree, a word-by-word gloss
and an English translation.

> Igbo was approved by the course lecturer as a substitute for a Cameroonian national
> language (see `docs/approval.md`).

## Pipeline

```
input sentence
   │  NFC normalisation (unicodedata)
   ▼
[ Lexer ]      src/igbo_compiler/lexer.py      → token table / lexical errors + suggestions
   ▼
[ Parser ]     src/igbo_compiler/parser.py     → parse tree / syntax errors (panic-mode recovery)
   ▼
[ Semantics ]  src/igbo_compiler/semantics.py  → AST, agreement checks, gloss, translation
```

## Team & responsibilities

| Part | Topic | Marks | Owner |
|---|---|---|---|
| 1 | Language study & corpus (`data/`) | 8 | Student 1 |
| 2 | Automata theory (`docs/automata.md`) | 12 | Student 2 |
| 3 | Lexical analyzer (`lexer.py`) | 10 | Student 2 |
| 4 | Grammar & parsing (`grammar.md`, `parser.py`) | 20 | Student 3 |
| 5 | Semantics (`semantics.py`) | 12 | Student 4 |
| 6 | Report, repo, presentation | 8 | All |

Fill in names in `docs/team.md`.

## Repository layout

```
data/
  lexicon.csv          ≥ 80 words: form, POS, gloss, features
  corpus.csv           40 sentences: 30 correct + 10 with labelled errors
src/igbo_compiler/
  normalize.py         NFC normalisation + tone-mark stripping
  lexer.py             tokenizer, token table, edit-distance suggestions
  parser.py            LL(1) / SLR(1) parser (Student 3)
  semantics.py         attribute grammar, agreement, gloss, translation (Student 4)
  cli.py               command-line entry point
tests/
  test_corpus.py       automated corpus test (runs on every push via GitHub Actions)
docs/
  language_profile.md  automata.md  grammar.md  semantics.md  report/
```

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m igbo_compiler "Nwoke hụrụ nwaanyị."           # run (from repo root, with PYTHONPATH=src)
pytest                                                  # run corpus tests
```

`pyproject.toml` sets `pythonpath = src` for pytest; for the CLI either
`pip install -e .` or `export PYTHONPATH=src`.

## Status

- [x] Repo scaffold, CI, normaliser, working lexer prototype
- [ ] Lexicon to 80+ words, corpus to 40 sentences (native-speaker checked)
- [ ] Automata constructions + pumping-lemma proof
- [ ] Grammar, FIRST/FOLLOW, LL(1) table, SLR(1) table, parser
- [ ] Semantic checks, gloss, translation
- [ ] Report (≤ 30 pages PDF) and 12-minute presentation
