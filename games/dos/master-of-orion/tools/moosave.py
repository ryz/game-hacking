#!/usr/bin/env python3
"""Edit a Master of Orion (DOS v1.3) save inside an exported .sav ZIP and write a new .sav.

  python3 games/dos/master-of-orion/tools/moosave.py SRC.sav OUT_NAME [--reserve BC] [--file SAVE7.GAM] [--info]

SRC.sav: a save exported by play.py (ZIP with MASTORI/SAVE7.GAM = the F10 / Continue Game file).
OUT_NAME: written to rom/saves/master-of-orion/OUT_NAME.sav (edited saves are not committed; rebuild them with
this tool from the committed game-made save). Load in a route with `sav:OUT_NAME,MENU,c` (playbook).

Known layout (verified 2026-11-30, playbook "Save file"): planets at 0x0000, 0xB8 bytes each, name (12 bytes,
NUL-padded) at +0; player 0's planetary reserve (BC, 16-bit little-endian) at 0x7414. No checksum seen.
"""
import argparse, struct, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
RESERVE = 0x7414
PLANET, PLANETS = 0xB8, 108


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out", nargs="?")
    ap.add_argument("--file", default="SAVE7.GAM")
    ap.add_argument("--reserve", type=int)
    ap.add_argument("--info", action="store_true")
    a = ap.parse_args()
    z = zipfile.ZipFile(a.src)
    names = {n.split("/")[-1].upper(): n for n in z.namelist()}
    if a.file.upper() not in names:
        sys.exit(f"{a.file} not in {a.src}: {sorted(names)}")
    inner = names[a.file.upper()]
    data = bytearray(z.read(inner))
    if a.info:
        print(f"{inner}: {len(data)} bytes, reserve {struct.unpack_from('<H', data, RESERVE)[0]} BC")
        for i in range(PLANETS):
            nm = data[i * PLANET:i * PLANET + 12].split(b"\0")[0]
            if nm and nm.isalpha():
                print(f"  planet {i:3d} @0x{i * PLANET:04x} {nm.decode()}")
    if a.reserve is not None:
        struct.pack_into("<H", data, RESERVE, a.reserve)
    if not a.out:
        return
    out = ROOT / "rom/saves/master-of-orion" / f"{a.out}.sav"
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as w:
        for info in z.infolist():
            w.writestr(info, bytes(data) if info.filename == inner else z.read(info.filename))
    print(out)


if __name__ == "__main__":
    main()
