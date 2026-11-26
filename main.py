#!/usr/bin/env python3
"""worst-pizza-topping: write one funny line pitching the worst pizza topping.

The line is built from two parts: a deadpan sales SETUP that names the pizza
and the topping, and a PUNCH that lands the twist word last. The program writes
the line with no trailing newline to /output/entry.txt (or $ENTRY_OUTPUT).
"""

import os
import sys

SETUP = "Now serving pizza topped with the foam off a puddle"
PUNCH = "locally sourced, fully committed, entirely inedible."


def build_line():
    """Join the setup and the punch into the single entry line."""
    return SETUP + ", " + PUNCH


def write_entry(line, out_path):
    """Write the line as UTF-8 with no trailing newline."""
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main():
    line = build_line()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    write_entry(line, out_path)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
