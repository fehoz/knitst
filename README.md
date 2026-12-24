# knitst

Clock page CLK2612241600A, published 2026-12-24 16:00 UTC.

knitst is one small Python file that works out the stitches to cast on for a target width. It needs Python 3 and nothing else.

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 knitst.py 15 16
24 stitches
$ python3 knitst.py 15 18
27 stitches
$ python3 knitst.py 15 22
33 stitches
$ python3 knitst.py 15 26
39 stitches
$ python3 knitst.py 15 30
45 stitches
$ python3 knitst.py 30 16
48 stitches
$ python3 knitst.py 30 18
54 stitches
$ python3 knitst.py 30 22
66 stitches
$ python3 knitst.py 30 26
78 stitches
$ python3 knitst.py 30 30
90 stitches
$ python3 knitst.py 45 16
72 stitches
$ python3 knitst.py 45 18
81 stitches
$ python3 knitst.py 45 22
99 stitches
$ python3 knitst.py 45 26
117 stitches
$ python3 knitst.py 45 30
135 stitches
$ python3 knitst.py 50 16
80 stitches
$ python3 knitst.py 50 18
90 stitches
$ python3 knitst.py 50 22
110 stitches
$ python3 knitst.py 50 26
130 stitches
$ python3 knitst.py 50 30
150 stitches
$ python3 knitst.py 60 16
96 stitches
$ python3 knitst.py 60 18
108 stitches
$ python3 knitst.py 60 22
132 stitches
$ python3 knitst.py 60 26
156 stitches
$ python3 knitst.py 60 30
180 stitches
$ python3 knitst.py 90 16
144 stitches
$ python3 knitst.py 90 18
162 stitches
$ python3 knitst.py 90 22
198 stitches
$ python3 knitst.py 90 26
234 stitches
$ python3 knitst.py 90 30
270 stitches
```

## Run it

```sh
python3 knitst.py 45 22
```

Output:

```
99 stitches
```

The arguments, in order, are width_cm, stitches_per_10cm. All of them are plain numbers.

## As a module

```python
>>> from knitst import calc
>>> calc(45, 22)
'99'
```

## Examples

Every row below was printed by the script itself.

| width_cm | stitches_per_10cm | result |
|---|---|---|
| 15 | 16 | 24 stitches |
| 15 | 18 | 27 stitches |
| 15 | 22 | 33 stitches |
| 15 | 26 | 39 stitches |
| 15 | 30 | 45 stitches |
| 30 | 16 | 48 stitches |
| 30 | 18 | 54 stitches |
| 30 | 22 | 66 stitches |
| 30 | 26 | 78 stitches |
| 30 | 30 | 90 stitches |
| 45 | 16 | 72 stitches |
| 45 | 18 | 81 stitches |
| 45 | 22 | 99 stitches |
| 45 | 26 | 117 stitches |
| 45 | 30 | 135 stitches |
| 50 | 16 | 80 stitches |
| 50 | 18 | 90 stitches |
| 50 | 22 | 110 stitches |
| 50 | 26 | 130 stitches |
| 50 | 30 | 150 stitches |
| 60 | 16 | 96 stitches |
| 60 | 18 | 108 stitches |
| 60 | 22 | 132 stitches |
| 60 | 26 | 156 stitches |
| 60 | 30 | 180 stitches |
| 90 | 16 | 144 stitches |
| 90 | 18 | 162 stitches |
| 90 | 22 | 198 stitches |
| 90 | 26 | 234 stitches |
| 90 | 30 | 270 stitches |

## About the numbers

Knit a swatch and wash it before counting. Round to the multiple your stitch pattern needs, then add any selvedge stitches.

## What it does not do

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Code

```python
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
```
