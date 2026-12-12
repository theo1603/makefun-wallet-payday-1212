#!/usr/bin/env python3
"""
A wallet speaks for itself, one day after the money arrived.

The whole entry is a single sentence. This script keeps that
sentence honest: it checks the length, refuses anything that
spills onto a second line, and drops the result where the
judges expect to find it.
"""

import os
import sys


# The entry itself. Everything else in this file is plumbing
# around these few words, so they get a name of their own.
WALLET_LINE = (
    "Yesterday I was Rp5.1 million fat; today rent took Rp1.8m, "
    "Mama got Rp1.5m, your 'one 12.12 Shopee sale' ate the rest, "
    "and I'm Rp31,000 guarding an Indomie receipt."
)

CHARACTER_LIMIT = 200


def check_the_line(text):
    """Guard the two rules that matter: one line, short enough."""
    assert text, "the wallet has to say something"
    assert "\n" not in text, "one line means one line"
    assert "\r" not in text, "no sneaky carriage returns either"
    assert len(text) <= CHARACTER_LIMIT, (
        f"{len(text)} characters is over the {CHARACTER_LIMIT} limit"
    )
    return text


def pick_a_destination():
    """
    Prefer the shared /output folder the grader reads from.

    Some machines will not let us write there, so fall back to
    a local output folder instead of failing outright.
    """
    preferred = "/output"
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join(preferred, "entry.txt")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def save_entry(text, destination):
    """Write the line with exactly one trailing newline."""
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
    return destination


def confirm_on_disk(text, destination):
    """
    Read the file back and make sure it holds exactly the line.

    Writing without checking is how a stray blank line or a
    truncated sentence slips through unnoticed, so compare the
    bytes on disk against what we meant to put there.
    """
    with open(destination, "rb") as handle:
        written = handle.read()
    expected = (text + "\n").encode("utf-8")
    assert written == expected, "what landed on disk is not the line"
    return len(written)


def main():
    line = check_the_line(WALLET_LINE.strip())
    where = save_entry(line, pick_a_destination())
    confirm_on_disk(line, where)

    print(line)
    print(f"({len(line)} characters, written to {where})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
