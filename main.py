"""Typing dots one-liner: one believable personal detail (cold coffee), twist = promoted to in-person."""

import os

TEXT = "Dots, gone — I set my cold coffee down like evidence: that message didn't die, it got promoted to a conversation we're having in person."
# gate: <=140 chars, exactly one personal detail, dots twist lands last


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
