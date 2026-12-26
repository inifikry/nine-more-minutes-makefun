"""Write the one line said to an alarm clock."""

import os

LINE = (
    "nine more minutes, i'll skip the shower, run for the bus, "
    "still on time, and tomorrow i'll go to bed at ten, deal?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
