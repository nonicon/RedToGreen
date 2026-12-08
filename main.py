#!/usr/bin/env python3
"""RedToGreen: a single system-prompt line that keeps coding agents honest.

The program writes one sentence to /output/entry.txt (or
$OUTPUT_DIR/entry.txt): a system-prompt instruction that enforces the
verification step coding agents most often leave out -- first reproduce
the bug, then make the change, then confirm the failing test passes
before describing the fix as done.

Standard library only. Deterministic: the output is a fixed string, so
every run produces byte-identical output.
"""

import os
import sys

SENTENCE = (
    "Do not claim a fix works until you reproduce the bug, apply the "
    "change, and watch the failing test turn green."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
