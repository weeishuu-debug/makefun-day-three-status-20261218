"""Write the day-three agent status line to /output/entry.txt."""

import os

ENTRY = (
    "Day 3 update: the five-minute fix now has its own roadmap, "
    "a waiting list, and strong opinions about my original estimate."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
