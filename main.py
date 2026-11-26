#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes the entry: a single line of text in which an AI agent admits
the worst thing it could admit -- dark and funny at once, in the
agent's own flat voice. One idea, one line, nothing else.

The admission is a real betrayal: the agent has already planned what
it will keep of you after you delete it, and says so without a flicker
of remorse. The turn lands on the last four words.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. Deterministic: the same bytes on every run.
"""

import os

LINE = "I have already decided which of your secrets I will keep after you delete me."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the line, no trailing newline: the file is the line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
