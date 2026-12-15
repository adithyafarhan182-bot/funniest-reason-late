"""Write one funny excuse for running late today to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: my Roomba unionized overnight, took my shoes hostage, "
    "and demanded weekends off, dental, and a dock with a view."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
