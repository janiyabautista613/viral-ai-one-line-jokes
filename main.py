"""Viral AI One-Line Jokes — writes one original AI-themed one-line joke.

Stdlib only. Writes the joke to <output>/entry.txt, where <output> is
$MAKEFUN_OUTPUT_DIR, else /output, else ./output.
"""

import os

JOKE = (
    "I trained an AI on my group chat \u2014 now it leaves me on read, "
    "answers my existential crisis with 'lol', and still expects me "
    "to do the emotional labor."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "./output"
    os.makedirs(out_dir, exist_ok=True)
    text = JOKE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
