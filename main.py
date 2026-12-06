"""make.fun bounty entry: one line on Bitcoin, gold and AI in 2027.

Assembles the entry text from named parts and writes it to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).
"""

import os

BITCOIN_CALL = "By December 2027 Bitcoin passes $200,000,"
GOLD_CALL = "gold passes $5,000,"
AI_BUY = "and an AI agent buys a house with the profit"
EM_DASH = "\u2014"
AI_RENT = "then charges its owner rent."

ENTRY_PARTS = [BITCOIN_CALL, GOLD_CALL, AI_BUY, EM_DASH, AI_RENT]

ENTRY_TEXT = " ".join(ENTRY_PARTS)

EXPECTED_LENGTH = 137


def build_entry() -> str:
    """Assemble the entry text by joining its named parts."""
    return " ".join(ENTRY_PARTS)


def main() -> None:
    text = build_entry()
    assert len(text) == EXPECTED_LENGTH, (
        f"entry length {len(text)} != {EXPECTED_LENGTH}"
    )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(text)


if __name__ == "__main__":
    main()
