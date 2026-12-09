#!/usr/bin/env python3
"""Writes the cat's one-line review of its human's life choices."""

import os

LINE = "Two stars: warm lap, decent food, but he works late, dates women who call me 'the other one', and still thinks the red dot is mine to catch."

def main():
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
