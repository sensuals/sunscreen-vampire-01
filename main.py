"""Write the sunscreen pitch line to entry.txt.

Round 1 ranked the first line 1638 of 1935: it never said the word
vampire and its guarantee needed decoding. This revision names the
vampire and the SPF up front, prices the bottle against 600 years of
thrall wages, offers a dawn test as proof, and ends on the firing.
"""

import os

ENTRY = (
    "Vampire, 600 years of wages for a daylight thrall, and our SPF 100 "
    "sunscreen costs $9, less than his lunch. Test it at dawn. Fire him at noon."
)

# The harness runs this program twice and compares the bytes, so the
# line above is a fixed constant: no clock, no randomness, no input.
OUTPUT_NAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
