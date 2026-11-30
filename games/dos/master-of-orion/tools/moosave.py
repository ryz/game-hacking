#!/usr/bin/env python3
"""Edit a Master of Orion (DOS v1.3) save inside an exported .sav ZIP and write a new .sav.

  python3 games/dos/master-of-orion/tools/moosave.py SRC.sav OUT_NAME [--reserve BC] [--poke OFF:SIZE=VAL ...]
          [--owner PLANET=PLAYER ...] [--pop PLANET=N ...] [--orbit PLAYER:PLANET:DESIGN=N ...] [--file SAVE7.GAM] [--info]

SRC.sav: a save exported by play.py (ZIP with MASTORI/SAVE7.GAM = the F10 / Continue Game file), or a name in
rom/saves/master-of-orion/. OUT_NAME: written to rom/saves/master-of-orion/OUT_NAME.sav (edited saves are not
committed; rebuild them with this tool from the committed game-made save). Load in a route with `sav:OUT_NAME,CONT`.

Layout (v1.3, 59036 bytes; from 1oom src/game/game_save_moo13.c, reserve verified 2026-11-30): planets at 0x0000,
0xB8 each (name +0, x +0xC, y +0xE, owner +0x36 (0xFFFF none), pop +0x3A, factories +0x3E, bases +0x5E);
fleets en route 0x4DA0 (0x1C each, count 0xE1B6); transports 0x6A10 (0x12 each, count 0xE1B8); empires
0x7118 + p*0xDD4 (race +0, contact +0xC, treaty +0xD8, spying +0x2A4, spies +0x2D6, reserve +0x2FC (32-bit),
orbits +0x3A2 + planet*0x18, ships per design at +0xC); events 0xDE80 (home planet per player +0xA0, Orion +0x9C,
Guardian +0x9E); players 0xE2D2, stars 0xE2D6, year 0xE232, end 0xE686, winner 0xE688, election held 0xE68C.
Offsets are little-endian. No checksum.
"""
import argparse, struct, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
EMP, EMPSZ = 0x7118, 0xDD4
RESERVE = EMP + 0x2FC
PLANET = 0xB8
FMT = {1: "<B", 2: "<H", 4: "<I"}


def num(s):
    return int(s, 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out", nargs="?")
    ap.add_argument("--file", default="SAVE7.GAM")
    ap.add_argument("--reserve", type=int)
    ap.add_argument("--poke", action="append", default=[], help="OFF:SIZE=VAL (hex or decimal)")
    ap.add_argument("--owner", action="append", default=[], help="PLANET=PLAYER (-1 = nobody)")
    ap.add_argument("--pop", action="append", default=[], help="PLANET=N")
    ap.add_argument("--orbit", action="append", default=[], help="PLAYER:PLANET:DESIGN=N ships in orbit")
    ap.add_argument("--info", action="store_true")
    a = ap.parse_args()
    src = Path(a.src)
    if not src.exists():
        src = ROOT / "rom/saves/master-of-orion" / f"{a.src}.sav"
    z = zipfile.ZipFile(src)
    names = {n.split("/")[-1].upper(): n for n in z.namelist()}
    if a.file.upper() not in names:
        sys.exit(f"{a.file} not in {src}: {sorted(names)}")
    inner = names[a.file.upper()]
    data = bytearray(z.read(inner))
    u16 = lambda o: struct.unpack_from("<H", data, o)[0]
    stars, players = u16(0xE2D6), u16(0xE2D2)
    if a.reserve is not None:
        struct.pack_into("<I", data, RESERVE, a.reserve)
    for p in a.poke:
        off, rest = p.split(":"); size, val = rest.split("=")
        struct.pack_into(FMT[int(size)], data, num(off), num(val) & ((1 << (8 * int(size))) - 1))
    for p in a.owner:
        i, o = p.split("="); o = num(o) & 0xFFFF
        struct.pack_into("<H", data, num(i) * PLANET + 0x36, o)
        struct.pack_into("<H", data, 0xE2E2 + num(i) * 2, o)
    for p in a.pop:
        i, n = p.split("=")
        struct.pack_into("<H", data, num(i) * PLANET + 0x3A, num(n))
        struct.pack_into("<H", data, 0xE3BA + num(i) * 2, num(n))
    for p in a.orbit:
        k, n = p.split("="); pl, i, d = (num(x) for x in k.split(":"))
        struct.pack_into("<H", data, EMP + pl * EMPSZ + 0x3A2 + i * 0x18 + 0xC + d * 2, num(n))
    if a.info:
        print(f"{inner}: {len(data)} bytes, year {u16(0xE232)}, {players} players, {stars} stars, "
              f"reserve {struct.unpack_from('<I', data, RESERVE)[0]} BC, end {u16(0xE686)}, "
              f"election held {u16(0xE68C)}, transports {u16(0xE1B8)}, fleets en route {u16(0xE1B6)}")
        for pl in range(players):
            eb = EMP + pl * EMPSZ
            print(f"  player {pl}: race {data[eb]} home {u16(0xDE80 + 0xA0 + pl * 2)} "
                  f"designs {u16(eb + 0x3A0)} spies {[u16(eb + 0x2D6 + k * 2) for k in range(6)]}")
        for i in range(stars):
            b = i * PLANET
            nm = data[b:b + 12].split(b"\0")[0].decode("latin-1")
            own = u16(b + 0x36)
            orb = [(pl, [u16(EMP + pl * EMPSZ + 0x3A2 + i * 0x18 + 0xC + d * 2) for d in range(6)])
                   for pl in range(players)]
            orb = " ".join(f"p{pl}:{s}" for pl, s in orb if any(s))
            print(f"  planet {i:3d} {nm:12s} x{u16(b + 0xC):4d} y{u16(b + 0xE):4d} type {u16(b + 0x20):2d} "
                  f"owner {'-' if own == 0xFFFF else own} pop {u16(b + 0x3A)} fact {u16(b + 0x3E)} "
                  f"bases {u16(b + 0x5E)} {orb}")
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
