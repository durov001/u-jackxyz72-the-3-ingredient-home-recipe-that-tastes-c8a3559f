"""Frozen Banana Soft-Serve — make.fun entry for The 3-Ingredient Home Recipe.

Writes one line (135 characters) to /output/entry.txt:
three pantry staples and one trick — frozen banana coins whipped
with cocoa and salt — that eats like a gelato scoop.
"""

import os

LINE = "Frozen bananas, cocoa, sea salt: blend the frozen coins with cocoa and a pinch of salt — soft-serve that tastes like a $9 gelato scoop."

# Gate: the entry must be 1..160 characters of non-blank UTF-8 text.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry line outside the gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
