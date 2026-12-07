#!/usr/bin/env python3
"""Indonesia in One Line entry.

Writes one line (at most 280 characters) promoting Indonesia to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
Standard library only; no network, no randomness.
"""

import os

# One concrete scene instead of a stack of adjectives: a stranger's warung
# by the sea, grilled fish and sambal on a banana leaf. It shows the food
# and the people at once, and sounds like somewhere the writer has sat.
LINE = (
    "In Indonesia, a warung owner you've just met will sit you by the sea, "
    "feed you grilled fish and sambal on a banana leaf, and refuse to let "
    "you leave hungry."
)

assert 1 <= len(LINE) <= 280 and LINE.strip(), "line must fit the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
