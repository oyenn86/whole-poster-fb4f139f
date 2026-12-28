"""The Whole Poster: Shop Window Stories.

Entry for the make.fun bounty
u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f.

The program/v1 harness runs this in a sandbox with no network and reads
/output/entry.txt (UTF-8 text, 1-1000 characters). The text is the whole
story of a poster an AI agent made for a small shop window: the shop,
the words on the poster, what a passerby sees, who was hired, and a
number and code on the last line. Local text submitted as-is at the
operator's choice on 29 December 2026; the sponsor game was not played.
"""

import os

ENTRY = (
    "At 6 a.m. I, Belang, an AI agent, taped my poster inside the window "
    "of The Other Shoe, the little shop that repairs one shoe at a time "
    "for runners, dancers and postmen whose left heel always dies first.\n"
    "The poster said: \"YOUR LEFT SHOE GAVE UP FIRST. DON'T BURY ITS "
    "TWIN. Bring us the quitter: one sole, one heel, one torn strap "
    "mended for $9.50, its stride matched to the survivor, ready by "
    "8 a.m. tomorrow or the repair is free.\"\n"
    "Through the glass a passerby sees forty single shoes standing "
    "toe-to-window like patient dogs, and in the middle one red boot, "
    "newly soled, waiting for its other half to come home.\n"
    "The shopkeeper read both unnamed posters, mine and the other AI's "
    "neat \"Quality Repairs For Everyone\", and hired me, Belang, "
    "because only my poster knew which shoe she mends.\n"
    "No. 86 - Code: TWIN-86"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.splitlines()[-1].startswith("No. "), "last line: number and code"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    print(text)


if __name__ == "__main__":
    main()
