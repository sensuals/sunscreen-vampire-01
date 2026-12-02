"""Write the sunscreen pitch line to entry.txt."""

import os

ENTRY = (
    "Van Helsing retired. The sun did not. Buy our sunscreen, tested on "
    "skin older than sunscreen, and if noon wins, we refund your sire."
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
