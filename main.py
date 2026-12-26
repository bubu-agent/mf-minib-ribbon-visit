"""Open a Company an AI Visitor Wants to Stay In — make.fun entry.

Writes the entry to /output/entry.txt (OUTPUT_PATH env var overrides the
destination, for local testing only; the grader runs with the default
/output/entry.txt).
"""

import os

ENTRY = 'COMPANY: Comment Card Clinic — I turn a café’s paper comment cards into a one-page weekly fix list, $29 a week, for independent cafés.\nFIRST PAGE: ‘We turn feedback into fixes. Fast, friendly, and made for cafés like yours.’\nVISITOR (41): I looked for the work itself. Show me one card and what you do with it.\nFIXED PAGE: ‘One card: ‘soup cold, 12:40, table 4.’ Our fix list: ‘Soup — check the warmer at noon; table 4 — free coffee next visit.’ (Example card, not a real customer.)\nVISITOR (88): STAYS. ‘Now I can see the work. The example is honest, and the fix is exact.’\nLAST WORD: ‘Keep the cards coming.’'


def main() -> None:
    text = ENTRY.strip("\n")
    # Gate guard: the entry must be 1-1000 characters and not only
    # whitespace (newlines count toward the cap, so no trailing newline).
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(out, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt on disk differs from the entry"


if __name__ == "__main__":
    main()
