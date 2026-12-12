"""Write the V1 flat insert as an ASCII DXF (millimetres, front view).

Only round, supplier-specified cutouts are supported. Unspecified ports remain
solid. This is a trial panel, independent of the metal rail behind it.
"""

import argparse
from math import isfinite
from pathlib import Path

WIDTH, HEIGHT = 176, 62
PORTS = {"router": 33, "ont": 88, "aux": 143}


def cutout(value):
    diameter = float(value)
    if not isfinite(diameter) or not 0 < diameter <= 22:
        raise argparse.ArgumentTypeError("Use a measured round cutout in (0, 22] mm.")
    return diameter


def panel(holes):
    records = []

    def emit(*fields):
        records.extend(map(str, fields))

    def circle(x, y_from_top, diameter):
        emit(0, "CIRCLE", 8, "CUT", 10, x, 20, HEIGHT - y_from_top, 30, 0, 40, diameter / 2)

    # R12 interchange. Set the importing application's unit to millimetres.
    emit(0, "SECTION", 2, "HEADER", 9, "$ACADVER", 1, "AC1009", 0, "ENDSEC")
    emit(0, "SECTION", 2, "ENTITIES")
    edges = [(0, 0), (WIDTH, 0), (WIDTH, HEIGHT), (0, HEIGHT), (0, 0)]
    for (x1, y1), (x2, y2) in zip(edges, edges[1:]):
        emit(0, "LINE", 8, "CUT", 10, x1, 20, y1, 30, 0, 11, x2, 21, y2, 31, 0)
    for x in (5, WIDTH - 5):
        for y in (5, HEIGHT - 5):
            circle(x, y, 3.4)
    for name, x in PORTS.items():
        if holes.get(name) is not None:
            circle(x, 23, cutout(holes[name]))
    emit(0, "ENDSEC", 0, "EOF")
    return "\n".join(records) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New DXF path. Existing files are protected.")
    for port in PORTS:
        parser.add_argument("--" + port, type=cutout, metavar="MM", help="Round panel cutout diameter")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".dxf":
        parser.error("Output must be a .dxf file.")
    try:
        with args.output.open("x", encoding="ascii", newline="\n") as target:
            target.write(panel(vars(args)))
    except FileExistsError:
        parser.error("Output file already exists. Select a new name.")
