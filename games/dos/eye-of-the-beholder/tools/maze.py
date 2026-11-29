#!/usr/bin/env python3
"""Eye of the Beholder (DOS 1.7): print a level's 32x32 map from LEVELn.MAZ inside the game's EOBDATA*.PAK.

  python3 games/dos/eye-of-the-beholder/tools/maze.py LEVEL [--at XX,YY|--pos HEX] [--raw X,Y]

Reads rom/eye-of-the-beholder.zip (never extracted to the repo). LEVELn.MAZ = width, height, faces (uint16 LE:
32, 32, 4), then 32*32 blocks of 4 bytes: the wall type of the block's north, east, south and west face (what
you see standing next to it, looking at it). 0 = open. Legend:
  #  solid block (all four faces are plain wall types 1/2)     .  open floor (all faces 0)
  D  a block whose faces include a door type (3, 8, 25, 28 ...: see the --raw bytes)   ?  any other mix
     (wall decorations: levers, buttons, alcoves, rubble, stairs; read the bytes with --raw)
  @  the party (--pos = RAM pos value, block = y*32+x; or --at x,y)
Position in RAM (playbook): pos word at 3292A = y*32 + x, facing byte at 3292C (0 N, 1 E, 2 S, 3 W).
"""
import argparse, io, os, struct, sys, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
ZIP = os.path.join(ROOT, "rom", "eye-of-the-beholder.zip")
DOORS = {3, 8, 12, 13, 24, 25, 26, 28, 29}


def pak_files(data):
    """{name: bytes} of a Westwood PAK: [uint32 offset][name\\0] ... up to the first file."""
    i, names = 0, []
    while True:
        off = struct.unpack_from("<I", data, i)[0]
        if off == 0:
            break
        j = data.index(b"\0", i + 4)
        names.append((data[i + 4:j].decode("latin1"), off))
        i = j + 1
        if i >= names[0][1]:
            break
    names.append(("", len(data)))
    return {n: data[o:names[k + 1][1]] for k, (n, o) in enumerate(names[:-1])}


def level(n):
    z = zipfile.ZipFile(ZIP)
    for name in sorted(z.namelist()):
        if name.upper().endswith(".PAK"):
            files = pak_files(z.read(name))
            if "LEVEL%d.MAZ" % n in files:
                m = files["LEVEL%d.MAZ" % n]
                w, h, f = struct.unpack_from("<HHH", m, 0)
                return w, h, [m[6 + 4 * b:10 + 4 * b] for b in range(w * h)]
    raise SystemExit("LEVEL%d.MAZ not found" % n)


def cell(faces):
    if not any(faces):
        return "."
    if all(v in (1, 2) for v in faces):
        return "#"
    if any(v in DOORS for v in faces):
        return "D"
    return "?"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("level", type=int)
    ap.add_argument("--at")
    ap.add_argument("--pos")
    ap.add_argument("--raw", action="append", default=[])
    a = ap.parse_args()
    w, h, blocks = level(a.level)
    at = None
    if a.pos:
        p = int(a.pos, 16)
        at = (p % w, p // w)
    elif a.at:
        at = tuple(int(v) for v in a.at.split(","))
    for r in a.raw:
        x, y = (int(v) for v in r.split(","))
        print("(%d,%d) pos %04X N E S W = %s" % (x, y, y * w + x, " ".join("%02X" % v for v in blocks[y * w + x])))
    if a.raw:
        return
    print("    " + "".join("%d" % (x // 10) for x in range(w)))
    print("    " + "".join("%d" % (x % 10) for x in range(w)))
    for y in range(h):
        print("%2d  " % y + "".join("@" if at == (x, y) else cell(blocks[y * w + x]) for x in range(w)))


if __name__ == "__main__":
    main()
