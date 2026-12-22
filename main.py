"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again."""

import os

# First-person printer voice, one petty concrete grudge: the ignored
# orange light, repaid exactly when the deadline arrives.
LINE = (
    "I jammed on page 2 of 2 because you ignored my blinking orange light "
    "for a month and only panic-feed me paper when your deadline can smell fear."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
