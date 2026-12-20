#!/usr/bin/env python3
"""Write the dog's text message to the competition output file.

The single line below is the artifact the judge reads: one short text a
dog would send its owner. Kept as a constant so every run is byte-identical.
"""
import os

TEXT = (
    "I buried your charger in the yard to keep it safe from burglars "
    "and now I can't find it. don't be mad, we dig at dawn. "
    "bring treats and the good shovel"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
