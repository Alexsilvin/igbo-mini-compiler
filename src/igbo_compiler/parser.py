"""Syntax analyzer for Igbo (Part 4 — Student 3).

TODO:
  * BNF grammar in docs/grammar.md (SVO, NP = N (Adj) (Poss) (Num), questions, negation)
  * FIRST/FOLLOW sets and LL(1) table -> predictive parser
  * LR(0) items + SLR(1) table
  * panic-mode error recovery using FOLLOW sets as synchronising tokens
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Node:
    label: str
    children: list["Node"] = field(default_factory=list)
    token: object | None = None

    def pretty(self, indent: int = 0) -> str:
        head = "  " * indent + self.label + (f" '{self.token.lexeme}'" if self.token else "")
        return "\n".join([head] + [c.pretty(indent + 1) for c in self.children])


@dataclass
class SyntaxErrorReport:
    message: str
    position: int


def parse(tokens):
    """Return (parse_tree | None, errors). Not implemented yet."""
    raise NotImplementedError("Parser not implemented yet (Part 4)")
