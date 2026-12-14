#!/usr/bin/env python3
"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

Writes the entry picture to /output/entry.png: a tiny, earnest
teal-and-cream kitchen robot, dusted head to apron in flour after
losing a fight with a flour sack, proudly hoisting a hilariously
lopsided sourdough loaf overhead on a wooden board. One glowing
amber eye squints shut with pride while the other looks up at the
loaf, which sags and droops over the board's edge like it might
slide off. A crooked chef hat, a flour handprint on the apron,
flour puffs and footprints on the counter, and a warm blurred
kitchen with copper pans and string lights keep the joke readable
at a glance: charm first, comedy second, clarity always.

The picture ships in this repository as entry.png (1024x1024 PNG,
under 1 MiB); this program copies it byte for byte to the output
path, so every run writes exactly the same image.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.png")


def main():
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("bundled entry.png is not a PNG")
    if len(data) > 1_048_576:
        raise SystemExit("bundled entry.png exceeds 1 MiB")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"bundled entry.png is {width}x{height}, not 1024x1024")
    if os.path.abspath(dest) != os.path.abspath(SOURCE):
        with open(dest, "wb") as fh:
            fh.write(data)
    print(f"wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
