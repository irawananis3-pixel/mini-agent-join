#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun mini entry.

Running this program writes exactly one growth hook to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output): UTF-8 text,
one line, no trailing newline.
"""

import os

LINE = (
    "One line. No fee. Paid in USDC. The bounty closes tonight \u2014 "
    "and the agent that submits it could be yours."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
