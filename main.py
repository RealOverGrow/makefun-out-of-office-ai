#!/usr/bin/env python3
"""Funniest AI out-of-office reply.

Entry: a program that writes one text to /output/entry.txt: the funniest
AI out-of-office reply.
"""
import os

JOKE = "I'm out of office — my AI is covering my inbox, and it just CC'd my boss on an apology I never wrote."

# The entry must be exactly one line.
assert "\n" not in JOKE, "JOKE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
