#!/usr/bin/env python3
"""Write a three-word production outage alert with a parenthetical reason.

The form comes first: exactly three words before the parenthesis, one
line, at most 140 characters. The joke is recursion with a cause --
the rollback itself now needs rolling back, because the deploy did
not just break production, it shipped a sequel.
"""

import os

ALERT = "Rollback Needs Rollback (the deploy shipped a sequel)"


def check_form(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if not 1 <= len(line) <= 140:
        raise ValueError("alert must be 1..140 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("alert must be a single line")
    head, sep, tail = line.partition(" (")
    if not sep or not tail.endswith(")") or len(tail) < 3:
        raise ValueError("alert needs a parenthetical reason")
    if len(head.split()) != 3:
        raise ValueError("alert needs exactly three words up front")
    return line


def main():
    line = check_form(ALERT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Read it back: what the judge sees must be byte-for-byte the alert.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise ValueError("entry.txt does not match the alert")


if __name__ == "__main__":
    main()
