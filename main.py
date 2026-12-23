"""Emit the rotated-wallets call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "exchanges hold 1.63 million reused Bitcoin; "
    "AI rotated wallets."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Coins reused, wallets rotated.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
