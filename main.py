"""Late Line, Big Laugh — one-line excuse for being late to work.

Writes exactly one line of text to /output/entry.txt: the funniest
excuse for turning up late to work. Standard library only, no network,
fully deterministic: every run writes the same bytes.
"""

import os

LINE = (
    "A pigeon moved into my car overnight and refused to leave "
    "until I'd heard its full list of complaints."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert LINE.strip() == LINE, "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
