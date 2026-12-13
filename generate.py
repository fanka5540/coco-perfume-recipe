"""Contest entry for "The Coco Mademoiselle Copycat Perfume Recipe Contest".

Writes the DIY perfume recipe to /output/entry.txt.
"""

import os

# Entry text (chosen from three candidates; see round notes).
LINE = "Mademoiselle, At Home (10 ml spray): In a clean 10 ml glass spray bottle add the base first: 4 drops patchouli, 2 vetiver, 3 vanilla extract, 4 white-musk fragrance oil. Roll the bottle between your palms for 10 seconds. Add the heart: 6 rose (May rose if labelled), 4 jasmine, 3 lychee fragrance oil. Add the top last: 6 Sicilian/sweet orange, 5 bergamot. Top up with 9 ml perfumer's alcohol (or 190-proof vodka), cap and shake 20 seconds. Rest in a dark cupboard 48 hours, shaking once a day; patch-test before wearing. My twist: the lychee goes in before the citrus, so the fruit sweetens the rose instead of shouting over it — bright orange first, rosy heart, clean musky-patchouli dry-down."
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
