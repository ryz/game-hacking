#!/usr/bin/env python3
"""Little Samson passwords: decode the ROM table and print password-entry tokens.

  python3 games/nes/little-samson/tools/pw.py            table of all passwords (ROM bank 24, $9947 / $99EF)
  python3 games/nes/little-samson/tools/pw.py GWLH       tokens that type GWLH on the password screen

Password screen (from the title menu PASSWORD): 32 symbols in 4 rows of 8, cursor index in $00
(row = bits 3-4, column = bits 0-2, starts on B), A enters the symbol, 4 symbols, then Start.
Check routine: bank 24 $97F0. Each table row: 4 bytes Easy, 4 bytes Normal (low 5 bits = symbol);
FF = no password. A matching row sets $3F (level) and $A2 from $99EF; Normal sets $9C=$80.
"""
import sys, pathlib
CS = "BCDFGHJKLMNPQRSTVWXZ0123456789?&"
ROOT = pathlib.Path(__file__).resolve().parents[4]


def table():
    d = (ROOT / "rom/little-samson.nes").read_bytes()[16:]
    b = d[24 * 0x2000:25 * 0x2000]
    pw, tab = b[0x1947:0x1947 + 0xA8], b[0x19EF:0x19EF + 0x2A]
    for i in range(21):
        e, n = pw[i * 8:i * 8 + 4], pw[i * 8 + 4:i * 8 + 8]
        s = lambda x: "----" if x == b"\xff" * 4 else "".join(CS[c & 31] for c in x)
        yield i, tab[2 * i], tab[2 * i + 1], s(e), s(n)


def tokens(word):
    cur, out = 0, []
    for ch in word.upper():
        t = CS.index(ch)
        dr, dc = (t >> 3) - (cur >> 3), (t & 7) - (cur & 7)
        out += (["down,w20"] * dr if dr > 0 else ["up,w20"] * -dr)
        out += (["right,w20"] * dc if dc > 0 else ["left,w20"] * -dc)
        out.append("a,w30")
        cur = t
    return ",".join(out)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(tokens(sys.argv[1]))
    else:
        print("row level($3F) $A2 easy normal")
        for i, lv, a2, e, n in table():
            print(f"{i:2d} {lv:02X} {a2:02X} {e} {n}")
