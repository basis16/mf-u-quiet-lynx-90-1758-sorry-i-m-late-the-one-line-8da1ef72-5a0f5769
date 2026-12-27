#!/usr/bin/env python3
"""Write the one-line late-reply excuse to the grader's output file.

The line leans on a small, recognisable failure: reading a message,
nodding at the phone as if the sender could see it, and then genuinely
waiting for a reply to a conversation that never actually happened.
"""

import os
from pathlib import Path

LINE = (
    "Sorry — I read this, nodded at my phone like you could see me, "
    "and I've been waiting for your reply ever since."
)


def output_path() -> Path:
    """Return where the entry text belongs.

    The grader sets MAKEFUN_OUTPUT_DIR when it wants the file somewhere
    specific; otherwise the entry goes to /output/entry.txt.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
