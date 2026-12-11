"""Semantic analyzer for Igbo (Part 5 — Student 4).

Igbo has no Bantu-style noun classes, so agreement checks focus on:
  * vowel harmony: 3sg pronoun ọ/o and verb suffixes must match the root's
    harmony set ({a, ị, ọ, ụ} vs {e, i, o, u})
  * negation suffix harmony: -ghị / -ghi
  * number: otu + singular noun; numerals > 1 with plural nouns (ụmụaka abụọ)
  * tense consistency: time adverb (ụnyaahụ, echi, taa) vs verb tense (-rV past, ga- future)

TODO: attribute grammar, AST construction, semantic error messages,
word-by-word gloss and English translation.
"""

HARMONY_A = set("aịọụ")   # "retracted" set
HARMONY_E = set("eiou")    # "advanced" set


def harmony_set(word: str):
    """Return 'A', 'E', or None based on the first harmonising vowel."""
    from .normalize import lookup_key
    for ch in lookup_key(word):
        if ch in HARMONY_A:
            return "A"
        if ch in HARMONY_E:
            return "E"
    return None


def analyze(tree):
    """Return (ast, semantic_errors, gloss, translation). Not implemented yet."""
    raise NotImplementedError("Semantic analysis not implemented yet (Part 5)")
