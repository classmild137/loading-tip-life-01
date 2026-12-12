#!/usr/bin/env python3
"""Write one loading-screen tip for real life to /output/entry.txt.

The tip is a fixed, hand-written sentence, so every run produces the
same bytes and the entry can be graded twice with identical results.
"""

import os
import sys

TIP = (
    "Tip: Ignored bills don't despawn; they level up, equip late-fee "
    "armor, and wait by your paycheck."
)

MAX_WORDS = 25
MAX_CHARS = 160


def output_path(argv):
    """Return where the entry goes.

    The grader runs with no arguments and expects /output/entry.txt.
    A path argument (or MAKEFUN_OUTPUT_DIR) only overrides that so the
    program can be tried locally without touching /output.
    """
    if len(argv) > 1:
        return argv[1]
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                        "entry.txt")


def validate(tip):
    """Check the tip against the bounty gate before writing anything."""
    assert 1 <= len(tip) <= MAX_CHARS, "tip outside 1-160 char gate"
    assert len(tip.split()) <= MAX_WORDS, "tip over 25 words"
    assert tip.strip() == tip and tip, "tip has stray whitespace"
    assert "\n" not in tip, "tip must be a single line"
    # One sentence: exactly one full stop, at the very end. (The colon
    # after "Tip" and the semicolon are pauses, not sentence breaks.)
    assert tip.endswith(".") and tip.count(".") == 1, \
        "tip must be a single sentence"
    # Loading-screen voice: address the player directly, second person.
    assert " your " in tip, "tip must speak to the player (second person)"


def main(argv):
    validate(TIP)

    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (TIP + "\n").encode("utf-8")
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), \
        "file must end with exactly one newline"
    with open(path, "wb") as handle:
        handle.write(data)

    # Read it back: the file must hold exactly the tip and one newline.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.decode("utf-8").rstrip("\n") == TIP
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
