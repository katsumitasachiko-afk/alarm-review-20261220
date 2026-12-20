"""Write the contest entry (one-line alarm clock review) to /output/entry.txt.

Gate (make.fun, binding): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. This program writes exactly one physical
line (a single trailing LF) and fails loudly if the text leaves the gate.
"""

import os
import sys

LINE = ("Held its snooze button down eleven minutes straight; "
        "it waited, then shrieked at 6:30 anyway. "
        "We don't talk about who won.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140

FILE_NAME = "entry.txt"


def entry_text() -> str:
    return LINE + "\n"


def check_gate(text: str) -> None:
    if len(text) < GATE_MIN_CHARS or len(text) > GATE_MAX_CHARS:
        raise ValueError(
            "entry is %d characters, outside the gate %d-%d"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")


def main() -> None:
    text = entry_text()
    check_gate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, FILE_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    if __debug__:
        print("wrote %s (%d bytes incl LF)" % (path, len(text.encode("utf-8"))),
              file=sys.stderr)


if __name__ == "__main__":
    main()
