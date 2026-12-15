"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, at most 140 characters) to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

HOLIDAY = (
    "The Great Houseplant Parade: carry your smallest plant on one "
    "slow lap of home, introducing it to every room like visiting royalty."
)


def main() -> None:
    assert 1 <= len(HOLIDAY) <= 140, len(HOLIDAY)
    assert HOLIDAY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY)


if __name__ == "__main__":
    main()
