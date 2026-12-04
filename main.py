#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke to /output/entry.txt and prints it.
"""

import os

LINE = "My coworker said 'quick question' at 4:58 PM, and by 5:47 it had a sequel, a prequel, and its own Slack channel."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        saved = f.read()
    if saved != LINE + "\n":
        raise SystemExit("entry.txt does not match the joke line")
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise SystemExit("joke line outside the 1-199 character gate")
    print(LINE)


if __name__ == "__main__":
    main()
