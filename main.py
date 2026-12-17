"""Kitchen Perfumery: an original inspired-by Libre recipe for one bottle."""

import os
import re

ENTRY = """Libre-Inspired Kitchen Perfume (original, one 10g bottle)
Use fragrance oils/accords and a 0.01g scale.
TOP: lavender 0.20g, mandarin 0.20g, blackcurrant 0.10g, petitgrain 0.10g
HEART: lavender 0.15g, orange blossom 0.25g, jasmine 0.20g
BASE: musk 0.25g, vanilla 0.20g, cedar 0.15g, ambergris accord 0.10g
Perfumer's alcohol: 8.10g (total 10.00g)
1. Tare the scale; weigh base, heart, then top into a clean 10ml glass spray bottle.
2. Add alcohol, cap, label with the date, and shake 30 seconds until clear.
3. Macerate 14 days in a dark, cool cupboard; shake daily for 7 days, then rest.
4. Test one spray; if harsh, rest 7 more days.
Patch test: spray inner elbow and wait 24 hours; do not use if redness or itching occurs. Keep from eyes, broken skin and flames.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris"):
        assert note in text.lower(), note
    grams = [float(x) for x in re.findall(r"(\d+\.\d+)g", text)]
    # First match is the 0.01g scale, last is the stated 10.00g total;
    # the ingredient amounts between them must sum to that total.
    assert abs(sum(grams[1:-1]) - grams[-1]) < 0.001, grams
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
