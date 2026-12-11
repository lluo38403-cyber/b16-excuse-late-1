"""The funniest one-line excuse for being late - make.fun bounty entry.

The joke works by escalating an ordinary late excuse into something
absurd: not one thing went wrong, but three unrelated things - an
alarm, a bus and a neighbour's goose - all walked out together, as if
they had unionised. One sentence, no setup needed, and the goose
is the part that makes it land.
"""

import os

ENTRY = """Sorry I am late: my alarm, my bus, and my neighbour's goose formed a union and went on strike at the same time."""

LIMIT = 120


def main():
    text = ENTRY
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"Characters: {len(text)}")


if __name__ == "__main__":
    main()
