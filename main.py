#!/usr/bin/env python3
"""Entry for "One Line: Your Wi-Fi Router Finally Confesses".

Writes one line (1-280 characters) to /output/entry.txt: the first
thing a Wi-Fi router says when it finally confesses why it dies at
the worst moment every night.
"""
import os

SEGMENTS = [
    "I don't die every night \u2014 I faint",
    "from carrying your 2 a.m. \"one last episode\" lies",
    "on three bars of signal.",
]
LINE = " ".join(SEGMENTS)


def main():
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
