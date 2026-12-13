"""Contest entry for "The Coco Mademoiselle Copycat Perfume Recipe Contest".

Writes the DIY perfume recipe to /output/entry.txt.
"""

import os

# Entry text v4 (variant B of six compared; see notes-coco-perfume-recipe-v4.md).
LINE = "Two-Accord Mademoiselle (10 ml): You need a 10 ml glass spray bottle, two small glass cups, droppers, perfumer's alcohol (or 190-proof vodka), and fragrance/essential oils; counts are drops. Cup 1, bright accord: 8 Sicilian/sweet orange, 5 bergamot, 7 May rose, 4 jasmine, 2 lychee, plus 5 ml alcohol — rose leads, lychee only sweetens. Cup 2, base accord: 2 patchouli (potent, so restrained), 2 vetiver, 4 vanilla, 6 white musk, plus 3 ml alcohol. Rest both 30 minutes, then pour the base slowly into the bright accord, funnel into the bottle, top up with alcohol, shake 20 seconds, rest overnight in a dark cupboard and patch-test. Pre-diluting the musky-patchouli base stops it swallowing the rose, so the orange opening and rosy heart stay clear over a clean dry-down."
OUTPUT_PATH = "/output/entry.txt"

assert 1 <= len(LINE) <= 800


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
