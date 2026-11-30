#!/usr/bin/env python3
"""Print the unit tables of a running play.py session (Fire Emblem NES).

  python3 games/nes/fire-emblem/tools/units.py [--name SESSION]

Blue (player) units: cartridge RAM 6A90, 27 bytes each; red (enemy) units: 7078, 27 bytes each
(layout from the StanHash/fe1 disassembly, include/structs/unit.asm; checked in play 2026-11-30).
An empty record has pid 00.
"""
import subprocess, sys

name = sys.argv[sys.argv.index("--name") + 1] if "--name" in sys.argv else "fire-emblem"

def peek(addr, n):
    out = subprocess.run([sys.executable, "tools/play.py", "--name", name, "peek", "%X" % addr, str(n)],
                         capture_output=True, text=True, check=True).stdout
    data = []
    for line in out.splitlines():
        parts = line.split()
        if len(parts) > 1 and all(len(p) == 2 for p in parts[1:]):
            data += [int(p, 16) for p in parts[1:]]
    return data

FIELDS = "pid jid lv hp mhp exp cell str skl wlv spd lck def mov u0e res y x u12".split()
for label, base, count in (("blue", 0x6A90, 20), ("red", 0x7078, 21)):
    raw = peek(base, 27 * count)
    print(f"{label} units at {base:04X}")
    print("  #  addr  " + " ".join(f"{f:>3}" for f in FIELDS) + "  items/uses")
    for i in range(count):
        r = raw[27 * i: 27 * i + 27]
        if len(r) < 27 or r[0] == 0:
            continue
        items = " ".join(f"{r[0x13 + k]:02x}/{r[0x17 + k]}" for k in range(4))
        print(f" {i:2} {base + 27 * i:04X}  " + " ".join(f"{v:3}" if f not in ('pid', 'jid', 'cell') else f"{v:3x}"
                                                       for f, v in zip(FIELDS, r)) + "  " + items)
