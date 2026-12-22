"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Reasoning behind the line: a printer excuse works best when the machine
sounds like it kept receipts. Generic tiredness is forgettable, so the line
gives this printer one concrete, petty grudge: its blinking orange warning
light was ignored for a month, and paper only appears in a panic when a
deadline is close enough to frighten everyone. Jamming on page 2 of 2 is
the cruelest timing because the job was almost finished, which makes the
revenge feel deliberate rather than mechanical. Writing in the printer's
own first-person voice, with no quotation marks and no title, keeps it as
exactly one spoken line under the 160-character limit.
"""

import os

# Structure: name the exact page where it died, state the month-long
# grudge about the ignored orange light, then end on the deadline detail
# that proves the printer chose its moment on purpose.
# Deadpan delivery matters: the machine is calm, the human is panicking.
LINE = (
    "I jammed on page 2 of 2 because you ignored my blinking orange light "
    "for a month and only panic-feed me paper when your deadline can smell fear."
)


def main():
    # The harness reads exactly one text file, so create the output
    # directory if needed and write the single line as UTF-8, no extras.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
