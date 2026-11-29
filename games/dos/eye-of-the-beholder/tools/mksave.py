#!/usr/bin/env python3
"""Eye of the Beholder (DOS 1.7): make a warp save from an exported save by changing level, square and facing.

  python3 games/dos/eye-of-the-beholder/tools/mksave.py NAME LEVEL X,Y FACING [--from saves/01_start.sav]

Writes rom/saves/eye-of-the-beholder/NAME.sav (DOSBox Pure save ZIP with EOB1/EOBDATA.SAV; never committed),
loaded in routes as `sav:NAME,TITLE,enter,w400` (title menu "Load game in progress"). The game keeps one save
slot, EOBDATA.SAV (33101 bytes); at offset 0x5B2 it holds the current level, the party square (y*32+x) and the
facing (0 N, 1 E, 2 S, 3 W), three uint16 LE; the same values are at 32928/3292A/3292C in RAM while playing.
The level is loaded fresh from LEVELn.MAZ/INF on Load (verified for level 2, 2026-11-29); levels visited in the
source save keep their state. Pick an open square (tools/maze.py LEVEL shows the map).
"""
import argparse, os, struct, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.normpath(os.path.join(HERE, ".."))
ROOT = os.path.normpath(os.path.join(GAME, "..", "..", ".."))
FACES = {"N": 0, "E": 1, "S": 2, "W": 3}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name")
    ap.add_argument("level", type=int)
    ap.add_argument("xy")
    ap.add_argument("facing", choices=sorted(FACES))
    ap.add_argument("--from", dest="src", default=os.path.join(GAME, "saves", "01_start.sav"))
    a = ap.parse_args()
    x, y = (int(v) for v in a.xy.split(","))
    src = zipfile.ZipFile(a.src)
    name = next(n for n in src.namelist() if n.upper().endswith("EOBDATA.SAV"))
    data = bytearray(src.read(name))
    if len(data) != 33101:
        raise SystemExit("unexpected EOBDATA.SAV size %d" % len(data))
    struct.pack_into("<HHH", data, 0x5B2, a.level, y * 32 + x, FACES[a.facing])
    out = os.path.join(ROOT, "rom", "saves", "eye-of-the-beholder", a.name + ".sav")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with zipfile.ZipFile(out, "w") as z:
        z.writestr(os.path.dirname(name) + "/", b"")
        z.writestr(name, bytes(data))
    print("%s: level %d (%d,%d) facing %s" % (out, a.level, x, y, a.facing))


if __name__ == "__main__":
    main()
