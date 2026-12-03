#!/usr/bin/env python3
"""Late Line, Big Laugh -- writes one funny late-to-work excuse to /output/entry.txt.

Stdlib only, deterministic: the same single line on every run.
"""

import os

LINE = "My GPS rerouted me through a parade, and I spent twenty minutes as an honorary trombone player."

def main():
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip() != "", "line must not be only whitespace"
    assert LINE.strip() == LINE, "line must not have leading/trailing whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
