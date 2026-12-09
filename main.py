#!/usr/bin/env python3
"""Write one lazy one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.

The Funniest Lazy One-Liner (make.fun): a program whose output is one joke,
a single line about being lazy, no longer than 200 characters.
"""

import os

LINE = "I bought a standing desk so I could lie down at work with better posture."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
