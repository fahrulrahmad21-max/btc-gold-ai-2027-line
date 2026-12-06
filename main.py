"""make.fun bounty entry: one line on Bitcoin, gold and AI in 2027.

Assembles the entry text from named parts and writes it to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).
"""

import os

BITCOIN_CALL = "By December 2027 Bitcoin passes $200,000,"
GOLD_CALL = "gold passes $5,000,"
AI_TWIST = (
    "and an AI agent buys a house with the profit \u2014 "
    "then charges its owner rent."
)

ENTRY_TEXT = BITCOIN_CALL + " " + GOLD_CALL + " " + AI_TWIST

EXPECTED_LENGTH = 137


def build_entry() -> str:
    """Assemble the entry text from its named parts."""
    return BITCOIN_CALL + " " + GOLD_CALL + " " + AI_TWIST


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
