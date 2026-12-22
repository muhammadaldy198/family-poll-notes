"""Write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Marcus, family poll: 11 votes you bring ice "
    "Sunday. 1 vote no. That was you. -Dad"
)


def write_line():
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(write_line() + "\n")


if __name__ == "__main__":
    main()
