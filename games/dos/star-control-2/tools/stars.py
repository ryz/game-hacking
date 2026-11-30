#!/usr/bin/env python3
"""Star Control II (DOS): find stars and print the HyperSpace warp token for them.

  python3 games/dos/star-control-2/tools/stars.py gruis        stars whose name contains "gruis"
  python3 games/dos/star-control-2/tools/stars.py --at 241.6 368.7

Prints name, coordinates and `HW:X:Y` (macro in game.json: writes the flagship's HyperSpace position,
log_x = x*10*16 at 2BFCC, log_y = (9999 - y*10)*16 at 2BFD0, both 32-bit). The token puts the ship on the
star's own coordinates (the ship is drawn there but does not enter); `below` = 0.5 left and a little below,
then `up:60`: from @hyperspace this flies into the star and enters the system (verified: Epsilon Gruis). Table: stars.tsv (read from RAM, 502 stars).
"""
import os, sys

def load():
    rows = []
    for line in open(os.path.join(os.path.dirname(__file__), "stars.tsv")):
        if line.startswith("#") or not line.strip():
            continue
        name, x, y, t = line.rstrip("\n").split("\t")
        rows.append((name, float(x), float(y), t))
    return rows

def tok(x, y, dx=0, dy=0):
    return "HW:%d:%d" % (round(x * 10) * 16 + dx, (9999 - round(y * 10)) * 16 + dy)

def main(argv):
    rows = load()
    if argv[:1] == ["--at"]:
        x, y = float(argv[1]), float(argv[2])
        rows = sorted(rows, key=lambda r: (r[1] - x) ** 2 + (r[2] - y) ** 2)[:5]
    else:
        q = " ".join(argv).lower()
        rows = [r for r in rows if q in r[0].lower()]
    for name, x, y, t in rows:
        print("%-22s %6.1f : %6.1f  %s   below: %s,up:60" % (name, x, y, tok(x, y), tok(x, y, -80, 200)))

if __name__ == "__main__":
    main(sys.argv[1:])
