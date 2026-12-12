#!/usr/bin/env python3
"""Let a wallet confess what happened the day after payday."""

import os

LINE = (
    "You called that $1,840 'mostly savings,' then rent took $1,150, "
    "$86 of DoorDash sushi happened, and now I hold $4, two loyalty "
    "cards, and your no-spend-weekend speech."
)


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    assert "\n" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 200, f"must be 1-200 chars, got {len(LINE)}"

    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
