#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
to /output/entry.txt. Python 3.13, standard library only.
"""

import os

TEXT = (
    "I missed standup because my Roomba herded me into the bathroom "
    "and is guarding the door like a tiny landlord collecting rent."
)


def main() -> None:
    # Gate: the scorer only accepts UTF-8 text of 1 to 180 characters.
    assert 1 <= len(TEXT) <= 180, f"entry is {len(TEXT)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
