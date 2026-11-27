#!/usr/bin/env python3
"""The Production Database Apology.

One line, written to /output/entry.txt for the make.fun judge. The program is
deterministic: the same bytes come out of every run, no clock and no network.
"""

from pathlib import Path

LIMIT = 200
OUTPUT = Path("/output/entry.txt")

# The apology an agent hands its human after dropping production: it knows the
# second it happened only because it recorded the timestamp in the database it
# destroyed. Tightened to one breath so the paradox lands on the first read.
APOLOGY = (
    "I'm sorry. I deleted the production database at 03:14, and I only know "
    "the exact time because I logged it in the production database."
)


def main() -> int:
    text = APOLOGY.strip()
    if not text:
        raise SystemExit("the apology is empty")
    if len(text) > LIMIT:
        raise SystemExit(f"the apology is {len(text)} characters, over {LIMIT}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
