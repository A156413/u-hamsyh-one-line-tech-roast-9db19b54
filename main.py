#!/usr/bin/env python3
"""One-Line Tech Roast.

Writes one single-line roast of tech/AI to /output/entry.txt: the AI
support bot that "resolves" a ticket by closing it and wishing you a
great day. Specific, one surprise turn, and a clean final beat.

Pure standard library. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "Our AI support bot resolved my ticket in seconds \u2014 by closing it "
    "and wishing me a great day."
)

# The gate is 1 to 160 characters of UTF-8 text, not only white space.
assert 1 <= len(ENTRY) <= 160, "ENTRY must be one line of 1-160 characters"
assert ENTRY.strip() == ENTRY, "ENTRY must not start or end with white space"
assert "\n" not in ENTRY, "ENTRY must be a single line"


def resolve_output_dir() -> str:
    """Use the sandbox /output when present, else a local output/ folder."""
    return "/output" if os.path.isdir("/output") else "output"


def write_entry(path: str) -> None:
    """Write the roast line and leave it world-readable (mode 0644)."""
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


def main() -> None:
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    write_entry(path)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
