#!/usr/bin/env python3
"""The One Percent Excuse.

Writes exactly one line to entry.txt: the excuse a laptop gives as it
dies at one percent battery. Deterministic: every run writes the same
bytes. Standard library only.
"""

import os

LINE = "I spent my last 1% taking your bank password with me."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Create the output directory only if it is missing. Never chmod an
    # existing directory (in particular never chmod /output itself).
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write((LINE + "\n").encode("utf-8"))
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
