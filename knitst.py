#!/usr/bin/env python3
"""knitst: stitches to cast on for a target width."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: width_cm, stitches_per_10cm."""
    return round(a*b/10)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: knitst.py width_cm stitches_per_10cm")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "stitches")
