#!/usr/bin/env python3
"""make.fun entry: One-Sentence Moon Restaurant Review.

Writes the one-line entry to /output/entry.txt and prints it.
"""
import os

ENTRY = "The Moon is a minimalist restaurant: stunning views, zero atmosphere, cheese aging for billions of years — come for romance, leave hungry."

def main():
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            continue
    print(ENTRY)

if __name__ == "__main__":
    main()
