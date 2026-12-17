#!/usr/bin/env python3
"""The Vacuum Has Tenure — a cat's one-line resignation letter for make.fun."""

import os

TEXT = (
    "This is my notice: the vacuum has tenure, the dog has benefits, "
    "and I am expected to use a box indoors."
)


def write_entry():
    """Write the resignation line exactly once, with a trailing newline."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
        handle.write("\n")
    return entry_path


def main():
    write_entry()


if __name__ == "__main__":
    main()
