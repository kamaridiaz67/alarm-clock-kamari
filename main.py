#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You. Writes entry to /output/entry.txt."""
import os
LINE = 'I did ring at seven — you snoozed me nine times, threw me at the wall, then blamed me for respecting your boundaries.'
def main():
    assert LINE.strip() and "\n" not in LINE
    assert len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt","w",encoding="utf-8").write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
