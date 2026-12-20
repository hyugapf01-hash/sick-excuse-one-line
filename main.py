#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick — make.fun entry.

Writes exactly one line (1-160 characters) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only.
Deterministic: same bytes every run.
"""

import os

# The excuse: a fake diagnosis with a physical gag, then the twist that
# the mattress acts like a rent-paying roommate with a claim on him.
LINE = (
    "Sorry boss, I've got severe bed gravity — every time I stand up, "
    "my mattress pulls me back down like it pays half the rent."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"Line must be 1-160 characters, got {len(line)}.")
    if "\n" in line or "\r" in line:
        raise ValueError("Line must be a single line.")
    if not line.strip():
        raise ValueError("Line must not be only whitespace.")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Self-check: what landed on disk is exactly the one line, no newline.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == line


if __name__ == "__main__":
    main()
