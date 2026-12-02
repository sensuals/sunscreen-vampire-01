"""Write the sunscreen pitch line to entry.txt."""

import os

ENTRY = (
    "Vampire, if our sunscreen fails and you turn to ash, the next bottle "
    "is free. It will not fail: this is the first SPF tested on undead "
    "skin, not tourists."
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
