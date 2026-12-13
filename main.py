"""Contest entry for "The Coco Mademoiselle Copycat Perfume Recipe Contest".

Writes the DIY perfume recipe to /output/entry.txt.
"""

import os

# Entry text v2 (chosen from three candidates; see notes-coco-perfume-recipe-v2.md).
LINE = "Weekend Mademoiselle (10 ml): You need a 10 ml glass spray bottle, droppers, perfumer's alcohol (or 190-proof vodka) and fragrance/essential oils. 1) Base first, because it lasts longest: 3 patchouli (potent, so go easy), 2 vetiver, 4 vanilla, 5 white musk. 2) Heart: 6 May rose, 4 jasmine, 3 lychee — rose leads, lychee only sweetens it. 3) Top last, as citrus fades fastest: 7 Sicilian/sweet orange, 5 bergamot. Fill to the neck with alcohol (about 9 ml), cap, shake 20 seconds, rest overnight in a dark cupboard, shake again and patch-test. Twist: dip a paper strip after each layer; if patchouli already shouts, use 1 drop less next batch — you tune the dry-down before citrus can hide it. Bright orange, rosy-jasmine heart, clean musky patchouli finish."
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
