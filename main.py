"""Write the one-line late excuse for the make.fun bounty.

Draft candidates considered while writing (kept out of the output):
- a toddler hiding keys in the freezer and charging a hug tax;
- searching for a phone with the phone's own flashlight;
- a goose blocking the driveway like a creditor.
The goose won: it is the most unexpected scene, it needs no setup,
and the punchline lands on the final words.
"""

import os

ENTRY = (
    "Sorry I'm late — a goose blocked my driveway like I owed it money, "
    "and I wasn't about to learn the interest rate."
)


def main() -> None:
    # Gate self-check: one line of UTF-8 text, 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
