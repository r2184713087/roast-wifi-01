#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

One Line, No Mercy: Roast Your Wi-Fi ($2, ends 2026-12-07 00:20 CST):
one line, at most 180 characters, roasting the entrant's own Wi-Fi and the
way it keeps betraying them. Judge (comedy club booker) weighs: a roast of
the Wi-Fi itself first, a precise recognisable burn second, surprise third,
one-breath rhythm fourth, worth repeating fifth.
"""
import os

LINE = "My Wi-Fi shows full bars and loads nothing, like a waiter who smiles, takes your order, and never comes back."

def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
