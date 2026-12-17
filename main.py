#!/usr/bin/env python3
"""My Machine Read My Mind.

A deterministic entry for the "Works on My Machine: The Funniest
One-Line AI Excuse" bounty: it writes one funny single line -- the
excuse an AI would put in a README -- to /output/entry.txt.

The joke: the author's machine is not a test environment, it is an
accomplice. It read the author's mind, forgave the undocumented .env,
and agreed to keep quiet about the three services that were never
committed. Your machine simply lacks that loyalty.
"""

import os

LINE = (
    "It works on my machine because my machine, unlike yours, has "
    "read my mind, forgiven my undocumented .env, and agreed never "
    "to mention the three services I forgot to commit."
)


def main() -> None:
    # Self-check against the published gate before writing anything:
    # /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space, and a single line.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    LINE.encode("utf-8")  # must be encodable as UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
