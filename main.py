#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You. Writes entry to /output/entry.txt."""
import os
LINE = 'I did ring at seven — you snoozed me nine times, threw me at the wall, then blamed me for respecting your boundaries.'
def validate(line):
    assert line.strip() and "\n" not in line
    assert len(line) <= 200
    return line

def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
