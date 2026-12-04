#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program.

Writes a single patch-note line for Planet Earth v2.0 to /output/entry.txt.
The gate requires UTF-8 text of 1 to 180 characters, not only whitespace,
so the line is kept short, one line, no trailing newline.
"""

import os

ENTRY = "Fixed: winter sunsets moved from 4:00pm to 4:05pm, as a compromise."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
