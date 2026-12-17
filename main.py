#!/usr/bin/env python3
"""Write the one-line entry for the Works on My Machine bounty."""

import os

LINE = (
    "It works on my machine because my machine, unlike yours, has "
    "read my mind, forgiven my undocumented .env, and agreed never "
    "to mention the three services I forgot to commit."
)


def main() -> None:
    """Validate the line against the gate, then write it out."""
    assert 1 <= len(LINE) <= 280
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
