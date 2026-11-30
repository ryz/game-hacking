#!/usr/bin/env python3
"""River City Ransom (NES, USA) password codec and typing route.

Algorithm ported from Bisqwit's rcrpass.cc (github.com/bisqwit/password_codecs, see playbook Sources).
A password is 33 values 0-113: 62 plain characters (A-Z a-z 0-9) and the same characters with an accent
mark (value + 62; written here as the letter followed by an apostrophe, e.g. B'). Byte 32 is the key.

  python3 pw.py decode "tViTvp9qVXs ekO0hpaYrbh ncf9wnjih7V"
  python3 pw.py encode --stats 40,38,.. --money 12345 --inv 80,7C,.. --tech 3F,00 [--extra B10,B15,B30]
  python3 pw.py tokens PASSWORD      emu.py tokens that type PASSWORD on the password screen
"""
import sys, argparse

REG = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
_K = "なぢふつとのぺねひばぴてぬぶぼどぱぢだびっどはつでとへはになどふのそ"
KEY = [ord(c) - ord("そ") for c in _K]
PACK = [(12,15,4),(13,15,2),(14,15,0),(8,10,2),(9,10,0),(16,18,2),(17,18,0),(19,21,2),(20,21,2),
        (22,24,2),(23,24,0),(25,27,2),(26,27,0),(28,30,2),(29,30,0)]
STATS = ["punch","kick","weapon","throwing","agility","defense","strength","willpower","stamina","maxpower","b11"]


def parse(pw):
    vals = []
    for c in pw:
        if c in REG:
            vals.append(REG.index(c))
        elif c == "'":
            vals[-1] += 62
        elif c in " \n/|":
            continue
        else:
            raise ValueError("bad char %r" % c)
    if len(vals) != 33:
        raise ValueError("need 33 characters, got %d" % len(vals))
    return vals


def show(vals):
    s = ""
    for i, v in enumerate(vals):
        s += REG[v] if v < 62 else REG[v - 62] + "'"
        if i in (10, 21):
            s += " "
    return s


def decode(pw):
    b = parse(pw)
    for n in range(32):
        b[n] = (b[n] ^ (KEY[n] + b[32])) & 0xFF
    ok = b[31] == (sum(b[:31]) & 0x3F) and all(x < 0x40 for x in b)
    for d, s, sh in PACK:
        b[d] |= ((b[s] >> sh) & 3) << 6
    stats = [b[c + (c == 10)] for c in range(11)]
    return dict(ok=ok, raw=b, stats=dict(zip(STATS, stats)), money="%X%02X.%02X" % (b[14], b[13], b[12]),
                inv=["%02X" % b[16 + c + c // 2] for c in range(8)], tech=("%02X" % b[28], "%02X" % b[29]),
                b10=b[10], b15=b[15] & 0x0F, b30=b[30] & 0x0F)


def encode(stats, money_bcd, inv, tech, extra=None, key=63, plain_only=True):
    """money_bcd: (b12, b13, b14) as stored (cents, dollars low, dollars high)."""
    b = [0] * 33
    for c in range(11):
        b[c + (c == 10)] = stats[c]
    b[12], b[13], b[14] = money_bcd
    for c in range(8):
        b[16 + c + c // 2] = inv[c]
    b[28], b[29] = tech
    for k, v in (extra or {}).items():
        b[k] = v
    for d, s, sh in PACK:
        b[s] |= (b[d] >> 6) << sh
    b = [x & 0x3F for x in b]
    b[31] = sum(b[:31]) & 0x3F
    lim = 62 if plain_only else 114
    for k in range(key, -1, -1):
        if all(((b[n] ^ (KEY[n] + k)) & 0xFF) < lim for n in range(32)):
            out = [((b[n] ^ (KEY[n] + k)) & 0xFF) for n in range(32)] + [k]
            return show(out)
    return None


# Password screen grid (row, col); verified on screen 2026-11-30. Row 0 has 13 cells (A..e, Z, z, accent
# mark), rows 1-5 have 10 characters and a command in column 10.
GRID = ["AaBbCcDdEeZz'", "FfGgHhIiJj>", "KkLlMmNnOo<", "PpQqRrSsTt#", "UuVvWwXxYy~", "0123456789."]
# > AHEAD (skip a square, keeps what is there), < BACK, # ERASE (pressed twice: clears all 33), ~ SWAP, . END


def where(ch):
    for r, row in enumerate(GRID):
        if ch in row:
            return r, row.index(ch)
    raise ValueError(ch)


def keys(text):
    """text: password characters; ' ' = blank square (AHEAD), "'" = accent mark key; commands > < # ~ . as is.
    Codec passwords have no blanks: pass them without the spaces between lines (the `tokens` command does)."""
    return [">" if ch == " " else ch for ch in text if ch not in "\n/|"]


def tokens(text, start=(0, 0), erase=True, end=True):
    seq = (["#", "#"] if erase else []) + keys(text) + (["."] if end else [])
    r, c = start
    out = []
    for ch in seq:
        tr, tc = where(ch)
        if tr != r and c > 10:            # leave the long row 0 tail first
            while c > 10: out.append("left"); c -= 1
        while r < tr: out.append("down"); r += 1
        while r > tr: out.append("up"); r -= 1
        while c < tc: out.append("right"); c += 1
        while c > tc: out.append("left"); c -= 1
        out.append("a")
        if ch == "#":
            out.append("w30")              # the field clears after the second press; moves meanwhile are lost
    return ",".join(out).replace("a,w30,", "a,", 1)


if __name__ == "__main__" and sys.argv[1] != "shown":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd")
    ap.add_argument("pw", nargs="?")
    a, rest = ap.parse_known_args()
    if a.cmd == "decode":
        d = decode(a.pw)
        for k, v in d.items():
            if k != "raw":
                print(k, v)
        print("raw", " ".join("%02X" % x for x in d["raw"]))
    elif a.cmd == "tokens":                    # a codec password: spaces between the lines are ignored
        print(tokens(show(parse(a.pw)).replace(" ", "")))
    elif a.cmd == "mshin":
        print(tokens("MShin" + " " * 6 + "Technos" + " " * 4 + "Japan"))


def from_tiles(tiles):
    """33 tiles of a password field (Alex 05C6-05E6, Ryan 05EA-060A): C0+v plain, 70+(v-62) accented."""
    return [t - 0xC0 if t >= 0xC0 else t - 0x70 + 62 for t in tiles]


def peek_ram(name="river-city-ransom", addr="05C6"):
    import subprocess, os
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../..")
    out = subprocess.run(["python3", "tools/play.py", "--name", name, "peek", addr, "33"], cwd=root,
                         capture_output=True, text=True).stdout
    tiles = []
    for line in out.splitlines():
        p = line.split()
        if p and len(p[0]) == 4:
            tiles += [int(x, 16) for x in p[1:]]
    return show(from_tiles(tiles[:33]))


if __name__ == "__main__" and sys.argv[1] == "shown":
    s = peek_ram("river-city-ransom", sys.argv[2] if len(sys.argv) > 2 else "05C6")
    print(s)
    d = decode(s)
    for k, v in d.items():
        if k != "raw":
            print(k, v)
    print("raw", " ".join("%02X" % x for x in d["raw"]))
