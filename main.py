#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

A small program whose output is one line holding a complete tiny story:
someone in it, something changing, and an ending that lands.

The story is built from three beats, so the line earns each of them:

* setup   — Mara has set two plates every night for ten years, waiting
  for a husband who left.
* turn    — tonight she sets one plate, and eats slowly: the ritual
  breaks.
* landing — the silence at the table, once a sign of waiting, belongs
  to her at last.

Deterministic, standard library only, no network. Writes the single
line to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
"""

import os

# The three beats of the tiny story, joined into one line.
SETUP = "For ten years Mara set two plates every night"
TURN = "tonight she set one, ate slowly"
LANDING = "and found the silence at the table belonged to her at last"

STORY = f"{SETUP}; {TURN}, {LANDING}."


def check_gate(text: str) -> None:
    """Validate the competition gate: 1-240 UTF-8 chars, one line."""
    stripped = text.strip()
    assert stripped, "the story must not be only whitespace"
    assert 1 <= len(stripped) <= 240, (
        f"line is {len(stripped)} chars, gate needs 1-240"
    )
    assert "\n" not in stripped, "the story must be exactly one line"
    # The line must still be a whole story: a character, a turn, an ending.
    assert "Mara" in stripped, "the story needs someone in it"
    assert "tonight" in stripped, "the story needs something changing"
    assert stripped.endswith("at last."), "the story needs an ending that lands"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = STORY.strip()
    check_gate(text)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
