"""The Most Honest 1-Sentence Pitch for a Bad Startup.

Writes one brutally honest one-sentence startup pitch to /output/entry.txt.
The pitch is a Silicon Valley founder's own words: it brags about disrupting
hydration with a premium smart bottle, then accidentally admits the product
only reminds you to drink water you already own.
"""

import os

ENTRY = "We're disrupting hydration with a $189 smart bottle that texts you to drink water you already own."


def main():
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError("entry must be 1-160 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
