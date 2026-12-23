"""Your Fridge Writes Your Dating Profile — make.fun entry.

The fridge, as dating-profile ghostwriter, vouches for its human from
the evidence on its shelves: oat milk, universal hot sauce, and
leftovers kept out of loyalty rather than hunger.
"""

import os

# Named parts of the one-line profile, in reading order.
FRIDGE_VOICE = "My fridge wrote this: low-maintenance,"
SHELF_EVIDENCE = "oat milk, hot sauce on everything,"
LOYALTY_CLAIM = "and leftovers kept a week out of loyalty, not hunger"
PUNCHLINE = "— swipe right for second helpings."

LINE = " ".join([FRIDGE_VOICE, SHELF_EVIDENCE, LOYALTY_CLAIM, PUNCHLINE])

# Gate: UTF-8 text of 1 to 200 characters, not only white space.
assert 1 <= len(LINE) <= 200, len(LINE)
assert LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
