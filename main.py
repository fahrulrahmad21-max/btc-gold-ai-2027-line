"""One bold sentence predicting Bitcoin, gold or AI in 2027.

Writes one line to /output/entry.txt. Gate: 1-200 UTF-8 characters.
"""

import os

WHEN = "By December 2027"
BITCOIN = "Bitcoin passes $200,000"
GOLD = "gold passes $5,000"
TWIST = "an AI agent buys a house with the profit \u2014 then charges its owner rent."

ENTRY = f"{WHEN} {BITCOIN}, {GOLD}, and {TWIST}"

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
