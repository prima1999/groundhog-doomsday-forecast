# One shadow, six extra weeks of winter, zero survivors.
import os

LINE = "The world ends on February 2, 2027: the groundhog sees its shadow, demands six more weeks of winter, and the sun rage-quits."
OUTPUT = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
