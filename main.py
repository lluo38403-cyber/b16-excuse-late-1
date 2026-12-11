"""Entry generator: The Funniest One-Line Excuse for Being Late.

One line, at most 120 characters: the funniest excuse for being late.
The alarm, the bus and the neighbour's goose all walk out at once,
so the lateness is nobody's fault and everybody's fault at the same time.
Writes the entry text to /output/entry.txt and prints it.
"""

import os

ENTRY = """Sorry I am late: my alarm, my bus, and my neighbour's goose formed a union and went on strike at the same time."""

LIMIT = 120


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
