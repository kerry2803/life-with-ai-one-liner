#!/usr/bin/env python3
"""One-line entry: daily life with AI assistants (max 140 characters)."""
import os

ENTRY = (
    "My wife found the AI chat planning her surprise party. "
    "She rated my secrecy 2 stars, its ideas 5."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back guard: the file on disk must be exactly the entry, within the cap.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY and 1 <= len(written) <= 140


if __name__ == "__main__":
    main()
