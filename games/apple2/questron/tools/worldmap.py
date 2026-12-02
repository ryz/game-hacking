#!/usr/bin/env python3
"""Print the overworld of the current continent from a play.py dump (overworld loaded).

  python3 games/apple2/questron/tools/worldmap.py work/play/q1/dump_X.json [--png OUT.png]

The map driver keeps the continent at $4000: 110 rows of 55 bytes, two squares per byte (even x = high
nibble), square (x, y) at $4000 + 55*y + x//2 (machine routine $18D1). Square codes: 0 water, 1 grass,
2 jungle, 3 mountain, 4 swamp, 5 castle, 6 town, 7-11 parked transport (horse, wam lamma, raft, clipper,
trained eagle), 12 and 15 dungeon, 13 cathedral, 14 fog.
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import basic

CH = "~.\"^,CT1234D+F%X"   # 7..11 transports shown as 1..5? kept simple below
SYM = {0: "~", 1: ".", 2: "\"", 3: "^", 4: ",", 5: "C", 6: "T", 7: "h", 8: "l", 9: "r", 10: "b", 11: "e",
       12: "D", 13: "+", 14: "%", 15: "X"}


def squares(m):
    g = []
    for y in range(110):
        row = []
        for x in range(110):
            b = m[0x4000 + 55 * y + x // 2]
            row.append(b >> 4 if x % 2 == 0 else b & 15)
        g.append(row)
    return g


if __name__ == "__main__":
    m = basic.load(sys.argv[1])
    g = squares(m)
    print("    " + "".join(str(x // 10) for x in range(110)))
    print("    " + "".join(str(x % 10) for x in range(110)))
    for y, row in enumerate(g):
        print(f"{y:3d} " + "".join(SYM[c] for c in row))
    print("special squares (x, y, code):")
    print([(x, y, c) for y, row in enumerate(g) for x, c in enumerate(row) if c >= 5])
    if "--png" in sys.argv:
        from PIL import Image
        pal = {0: (40, 80, 200), 1: (60, 160, 60), 2: (20, 100, 20), 3: (140, 110, 80), 4: (100, 160, 140),
               5: (255, 255, 255), 6: (255, 200, 0), 12: (255, 0, 0), 13: (255, 0, 255), 14: (200, 200, 200),
               15: (255, 80, 0)}
        im = Image.new("RGB", (110, 110))
        for y, row in enumerate(g):
            for x, c in enumerate(row):
                im.putpixel((x, y), pal.get(c, (0, 0, 0)))
        im.resize((440, 440), Image.NEAREST).save(sys.argv[sys.argv.index("--png") + 1])
