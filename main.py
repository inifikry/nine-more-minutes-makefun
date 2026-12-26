"""Write the one line said to an alarm clock.

The bargain is deliberately specific: nine more minutes now, paid for
with a skipped shower and a run for the bus, plus a promise that
tomorrow starts with an earlier bedtime.
"""

import os

LINE = (
    "nine more minutes, i'll skip the shower, run for the bus, "
    "still on time, and tomorrow i'll go to bed at ten, deal?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Exactly one line: the 114-character bargain plus a newline.
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
