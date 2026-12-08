"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction for crypto and AI in 2027
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
"""

import os
from pathlib import Path

# The prediction: one sharp statement, no lists, no hedging.
# It commits to a concrete, checkable outcome for 2027 — an autonomous
# AI agent earning real money entirely on-chain — and ties crypto
# (stablecoins, private keys) directly to AI agency.
PREDICTION = (
    "By the end of 2027, an autonomous AI agent will earn its first "
    "$1 million entirely on-chain — coding, trading and billing "
    "clients in stablecoins — without any human ever holding its "
    "private keys."
)


def output_path() -> Path:
    """Resolve where entry.txt should be written."""
    base = os.environ.get("OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    # The gate requires 1-200 characters of UTF-8 text; fail loudly
    # here rather than shipping an entry the scorer would refuse.
    if not 1 <= len(PREDICTION) <= 200:
        raise ValueError(
            f"prediction is {len(PREDICTION)} characters, must be 1-200"
        )
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # A single line: the prediction, nothing else.
    path.write_text(PREDICTION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
