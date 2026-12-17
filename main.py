"""The Pillow's Alibi: write one funny line to /output/entry.txt."""

import os

LINE = (
    "You cried into me all night about quitting that job, "
    "so I let you sleep in — happy first day of freedom."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "the alibi must fit the 160-character limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
