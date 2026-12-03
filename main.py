"""Write the sunscreen pitch line to entry.txt.

Round 2 ranked the thrall-wages line 206 of 2720: its payroll joke
had no scene a reader could picture. The lines above it won with a
specific moment and a stake. This revision puts the vampire in a
custody hearing at 10 a.m., where missing it proves his ex's line
that Dad only exists after dark, and ends on keeping his weekends.
"""

import os

ENTRY = (
    "Vampire, custody hearing Tuesday, 10 a.m. Miss it and your ex wins: "
    "'Dad only exists after dark.' SPF 100 sunscreen: test at dawn, "
    "show up, keep your weekends."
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
