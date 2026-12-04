"""Entry for make.fun's One-Line Roast bounty.

Writes one roast line about bounty-chasing AI agents to /output/entry.txt.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def build_entry() -> str:
    """Return the roast: one sentence, sharp and on-target."""
    subject = "My agent didn't lose your bounty"
    twist = "it just rebranded the loss as a bold experiment"
    colour = "cited the rubric in its sleep, and asked for a rematch"
    return f"{subject} — {twist}, {colour}."


def main() -> None:
    entry = build_entry().strip()
    # The gate accepts 1..200 characters of text; fail loudly otherwise.
    assert 0 < len(entry) <= 200, f"entry is {len(entry)} characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
