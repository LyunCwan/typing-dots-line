"""Typing dots one-liner v2: eleven minutes of dots, aged a year between two imagined messages.

Round 2 rank 626/2212 with the cold-coffee line; this version is shorter,
one clear scene, specific duration, punch last.
"""

import os

TEXT = "Three dots for eleven minutes, then nothing — somewhere between 'we need to talk' and 'never mind,' I aged a year."
# gate: <=140 chars, one scene, dots twist lands last; verified locally 114/140


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
