#!/usr/bin/env python3
"""Questron (Apple II) runs as an Applesoft BASIC program: list it and its variables from a play.py dump.

  python3 tools/play.py --name q1 dump X            # dump of the moment you want
  python3 games/apple2/questron/tools/basic.py vars work/play/q1/dump_X.json
  python3 games/apple2/questron/tools/basic.py list work/play/q1/dump_X.json [--from LINE] [--to LINE]
  python3 games/apple2/questron/tools/basic.py float 8973      # 5 bytes of an Applesoft float, for poke: tokens

Pointers from zero page: TXTTAB $67, VARTAB $69, ARYTAB $6B, STREND $6D (Applesoft's own).
"""
import json, sys, math

TOK = ("END FOR NEXT DATA INPUT DEL DIM READ GR TEXT PR# IN# CALL PLOT HLIN VLIN HGR2 HGR HCOLOR= HPLOT DRAW "
       "XDRAW HTAB HOME ROT= SCALE= SHLOAD TRACE NOTRACE NORMAL INVERSE FLASH COLOR= POP VTAB HIMEM: LOMEM: "
       "ONERR RESUME RECALL STORE SPEED= LET GOTO RUN IF RESTORE & GOSUB RETURN REM STOP ON WAIT LOAD SAVE DEF "
       "POKE PRINT CONT LIST CLEAR GET NEW TAB( TO FN SPC( THEN AT NOT STEP + - * / ^ AND OR > = < SGN INT ABS "
       "USR FRE SCRN( PDL POS SQR RND LOG EXP COS SIN TAN ATN PEEK LEN STR$ VAL ASC CHR$ LEFT$ RIGHT$ MID$").split()


def load(path):
    d = json.load(open(path))
    m = bytearray(0x30000)
    for k, v in d.items():
        m[int(k, 16)] = v
    return m


def w(m, a):
    return m[a] | m[a + 1] << 8


def fl(b):
    if b[0] == 0:
        return 0.0
    man = ((b[1] | 0x80) << 24 | b[2] << 16 | b[3] << 8 | b[4]) / 2 ** 32
    v = man * 2 ** (b[0] - 0x80)
    return -v if b[1] & 0x80 else v


def tofloat(x):
    if x == 0:
        return bytes(5)
    s = 0x80 if x < 0 else 0
    x = abs(x)
    e = math.floor(math.log2(x)) + 1
    man = round(x / 2 ** e * 2 ** 32)
    if man >= 2 ** 32:
        man >>= 1; e += 1
    b = man.to_bytes(4, "big")
    return bytes([e + 0x80, (b[0] & 0x7F) | s]) + b[1:]


def variables(m):
    a, end = w(m, 0x69), w(m, 0x6B)
    out = []
    while a < end:
        n0, n1 = m[a], m[a + 1]
        nm = (chr(n0 & 0x7F) + chr(n1 & 0x7F)).rstrip("\0")
        b = m[a + 2:a + 7]
        if n0 & 0x80 and n1 & 0x80:
            v = b[0] << 8 | b[1]; v -= 65536 * (v > 32767); nm += "%"
        elif n1 & 0x80:
            nm += "$"; v = repr(bytes(x & 0x7F for x in m[w(m, a + 3):w(m, a + 3) + b[0]]).decode("latin1"))
        else:
            v = fl(b); v = int(v) if v == int(v) else round(v, 4)
        out.append((a, nm, v))
        a += 7
    return out


def arrays(m):
    """(addr of first element, name, dims, element size, values) for every array."""
    a, end = w(m, 0x6B), w(m, 0x6D)
    out = []
    while a < end:
        n0, n1 = m[a], m[a + 1]
        nm = (chr(n0 & 0x7F) + chr(n1 & 0x7F)).rstrip("\0")
        size = w(m, a + 2)
        nd = m[a + 4]
        dims = [m[a + 5 + 2 * i] << 8 | m[a + 6 + 2 * i] for i in range(nd)][::-1]
        e = a + 5 + 2 * nd
        if n0 & 0x80 and n1 & 0x80:
            nm += "%"; es = 2
            vals = [(m[e + 2 * i] << 8 | m[e + 2 * i + 1]) for i in range((a + size - e) // 2)]
            vals = [v - 65536 if v > 32767 else v for v in vals]
        elif n1 & 0x80:
            nm += "$"; es = 3
            vals = [bytes(x & 0x7F for x in m[w(m, e + 3 * i + 1):w(m, e + 3 * i + 1) + m[e + 3 * i]]).decode("latin1")
                    for i in range((a + size - e) // 3)]
        else:
            es = 5
            vals = [fl(m[e + 5 * i:e + 5 * i + 5]) for i in range((a + size - e) // 5)]
        out.append((e, nm, dims, es, vals))
        if size == 0:
            break
        a += size
    return out


def listing(m, lo=0, hi=65535):
    a = w(m, 0x67)
    while True:
        nxt = w(m, a)
        if nxt == 0 or nxt <= a:
            break
        ln = w(m, a + 2)
        s, i = "", a + 4
        while m[i]:
            c = m[i]
            s += (" " + TOK[c - 0x80] + " ") if 0x80 <= c < 0x80 + len(TOK) else chr(c & 0x7F)
            i += 1
        if lo <= ln <= hi:
            print(ln, s)
        a = nxt


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "float":
        print(tofloat(float(sys.argv[2])).hex().upper())
    elif cmd == "vars":
        for a, nm, v in variables(load(sys.argv[2])):
            print(f"{a:04X} {nm}={v}")
    elif cmd == "arrays":
        # element (i, j, k) of an array with dims (d0, d1, ...) sits at first + es * (i + (d0+1) * (j + (d1+1) * k))
        for e, nm, dims, es, vals in arrays(load(sys.argv[2])):
            print(f"{e:04X} {nm}{tuple(dims)} x{es}: {vals[:64]}")
    elif cmd == "list":
        lo = int(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else 0
        hi = int(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else 65535
        listing(load(sys.argv[2]), lo, hi)
