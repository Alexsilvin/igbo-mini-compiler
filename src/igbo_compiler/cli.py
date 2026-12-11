"""Command-line entry point: python -m igbo_compiler "sentence"."""
import sys

from . import parser, semantics
from .lexer import token_table, tokenize


def run(sentence: str) -> int:
    print(f"Input: {sentence}\n")
    tokens, lex_errors = tokenize(sentence)
    print("== Token table ==")
    print(token_table(tokens))
    for e in lex_errors:
        print(e)
    if lex_errors:
        return 1

    try:
        tree, syn_errors = parser.parse(tokens)
    except NotImplementedError as e:
        print(f"\n[{e}]")
        return 0
    for e in syn_errors:
        print(f"Syntax error at {e.position}: {e.message}")
    if tree:
        print("\n== Parse tree ==\n" + tree.pretty())

    try:
        _ast, sem_errors, gloss, translation = semantics.analyze(tree)
    except NotImplementedError as e:
        print(f"\n[{e}]")
        return 0
    for e in sem_errors:
        print(f"Semantic error: {e}")
    print(f"\nGloss:       {gloss}\nTranslation: {translation}")
    return 1 if (syn_errors or sem_errors) else 0


def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: python -m igbo_compiler "Nwoke hụrụ nwaanyị."')
        sys.exit(2)
    sys.exit(run(" ".join(sys.argv[1:])))


if __name__ == "__main__":
    main()
