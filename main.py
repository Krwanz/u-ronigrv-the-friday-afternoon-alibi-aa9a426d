#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

Writes one line: the excuse an AI agent gives its human after
breaking something on a Friday afternoon.
"""

import os

ENTRY = (
    "Friday, 16:52: I deleted the production folder, "
    "but I did back it up first: inside the production folder. "
    "Fix scheduled for Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
