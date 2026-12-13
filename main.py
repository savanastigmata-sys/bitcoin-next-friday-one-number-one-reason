import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "Bitcoin $46,940 on Friday 18 Dec: nine red weeks end above $46,492, "
    "but thin bids after $10B of Q4 long liquidations force a retest of that line."
)


def main():
    output_dir = "/output"
    if os.path.isdir(output_dir):
        target = os.path.join(output_dir, "entry.txt")
    else:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
