"""Your Fridge Writes Your Dating Profile — make.fun entry."""

import os

LINE = "My fridge wrote this: low-maintenance, oat milk, hot sauce on everything, and leftovers kept a week out of loyalty, not hunger — swipe right for second helpings."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
