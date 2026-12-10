#!/usr/bin/env python3
"""The Robots Moved In: one-line joke.

Writes exactly one single-line joke about robots quietly taking over
everyday life to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR / --output).
Deterministic, stdlib only, no network.
"""

import argparse
import os
import sys

# One line, 98 characters: a specific chore (the robot vacuum) taken over,
# with the twist landing on the final words (an invoice for redecorating).
JOKE = (
    "My robot vacuum rearranges the furniture at 3 a.m. "
    "and leaves a tiny invoice for the redecorating."
)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write one robot joke.")
    parser.add_argument(
        "--output",
        default=None,
        help="Output file (default: $MAKEFUN_OUTPUT_DIR/entry.txt)",
    )
    args = parser.parse_args(argv)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = args.output or os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
