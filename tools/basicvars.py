"""Games written in Microsoft BASIC (Apple II Applesoft, C64 BASIC V2): their program, variables and arrays, live.

  python3 tools/basicvars.py SLUG --route ROUTE vars            simple variables: address of the value, name, value
  python3 tools/basicvars.py SLUG --route ROUTE arrays          arrays: address of element 0, name, dims, values
  python3 tools/basicvars.py SLUG --route ROUTE list [FROM [TO]]   the program listing (line numbers FROM-TO)
  python3 tools/basicvars.py SLUG --route ROUTE diff ROUTE2     variables whose value differs between two routes
  python3 tools/basicvars.py float 8973                         the 5 bytes of a BASIC float (for poke:)

Integer `find` does not see BASIC numbers: they are 5-byte floats (exponent, then 4 mantissa bytes, sign in the
first). Write one with the route token `set:ADDR=VALUE:5:msfloat` (ADDR = the value's address as `vars` prints
it). Simple variables keep their place once created, but arrays move up 7 bytes whenever the program creates a
new simple variable: read an array's address with `arrays` at the exact point of the route where you poke.
Pointers: Applesoft TXTTAB/VARTAB/ARYTAB/STREND at $67/$69/$6B/$6D, C64 BASIC at $2B/$2D/$2F/$31.
Promoted from games/apple2/questron/tools/basic.py (Questron scout) and the C64 wish (Phantasie capture).
"""
import math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

APPLESOFT = ("END FOR NEXT DATA INPUT DEL DIM READ GR TEXT PR# IN# CALL PLOT HLIN VLIN HGR2 HGR HCOLOR= HPLOT DRAW "
             "XDRAW HTAB HOME ROT= SCALE= SHLOAD TRACE NOTRACE NORMAL INVERSE FLASH COLOR= POP VTAB HIMEM: LOMEM: "
             "ONERR RESUME RECALL STORE SPEED= LET GOTO RUN IF RESTORE & GOSUB RETURN REM STOP ON WAIT LOAD SAVE DEF "
             "POKE PRINT CONT LIST CLEAR GET NEW TAB( TO FN SPC( THEN AT NOT STEP + - * / ^ AND OR > = < SGN INT ABS "
             "USR FRE SCRN( PDL POS SQR RND LOG EXP COS SIN TAN ATN PEEK LEN STR$ VAL ASC CHR$ LEFT$ RIGHT$ "
             "MID$").split()
C64 = ("END FOR NEXT DATA INPUT# INPUT DIM READ LET GOTO RUN IF RESTORE GOSUB RETURN REM STOP ON WAIT LOAD SAVE "
       "VERIFY DEF POKE PRINT# PRINT CONT LIST CLR CMD SYS OPEN CLOSE GET NEW TAB( TO FN SPC( THEN NOT STEP + - * / "
       "^ AND OR > = < SGN INT ABS USR FRE POS SQR RND LOG EXP COS SIN TAN ATN PEEK LEN STR$ VAL ASC CHR$ LEFT$ "
       "RIGHT$ MID$ GO").split()
DIALECT = {"apple2": (0x67, APPLESOFT), "c64": (0x2B, C64)}


def fl(b):
    """A 5-byte Microsoft BASIC float as a number."""
    if b[0] == 0:
        return 0.0
    man = ((b[1] | 0x80) << 24 | b[2] << 16 | b[3] << 8 | b[4]) / 2 ** 32
    v = man * 2 ** (b[0] - 0x80)
    return -v if b[1] & 0x80 else v


def tofloat(x):
    """A number as a 5-byte Microsoft BASIC float (exact for integers up to 2**32)."""
    if x == 0:
        return bytes(5)
    s = 0x80 if x < 0 else 0
    x = abs(x)
    e = math.floor(math.log2(x)) + 1
    man = round(x / 2 ** e * 2 ** 32)
    if man >= 2 ** 32:
        man >>= 1
        e += 1
    if not 0 < e + 0x80 < 256:
        raise ValueError("%r is out of range for a BASIC float" % x)
    b = man.to_bytes(4, "big")
    return bytes([e + 0x80, (b[0] & 0x7F) | s]) + b[1:]


class Basic:
    def __init__(self, mem, platform):
        if platform not in DIALECT:
            raise SystemExit("no Microsoft BASIC known for platform %r (apple2, c64)" % platform)
        self.m, self.platform = mem, platform
        p, self.tok = DIALECT[platform]
        self.txt, self.var, self.ary, self.end = (self.w(p + 2 * i) for i in range(4))

    def w(self, a):
        return self.m[a] | self.m[a + 1] << 8

    def text(self, a, n):
        s = bytes(self.m[a:a + n])
        return (bytes(c & 0x7F for c in s) if self.platform == "apple2" else s).decode("latin1")

    def name(self, a):
        n0, n1 = self.m[a], self.m[a + 1]
        nm = (chr(n0 & 0x7F) + chr(n1 & 0x7F)).rstrip("\0")
        kind = "%" if n0 & 0x80 and n1 & 0x80 else "$" if n1 & 0x80 else "fn" if n0 & 0x80 else ""
        return nm, kind

    def variables(self):
        """[(address of the value, name, value)] in the order the program created them."""
        out, a = [], self.var
        while a < self.ary and a + 7 <= len(self.m):
            nm, kind = self.name(a)
            b = self.m[a + 2:a + 7]
            if kind == "%":
                v = b[0] << 8 | b[1]
                v -= 65536 * (v > 32767)
            elif kind == "$":
                v = repr(self.text(self.w(a + 3), b[0]))
            elif kind == "fn":
                v = "(function)"
            else:
                v = fl(b)
                v = int(v) if v == int(v) else round(v, 4)
            out.append((a + 2, nm + (kind if kind != "fn" else "()"), v))
            a += 7
        return out

    def arrays(self):
        """[(address of element 0, name, dims, element size, values)]. Element (i, j, ...) of dims (d0, d1, ...)
        sits at first + size * (i + (d0 + 1) * (j + ...)): the first index runs fastest."""
        out, a = [], self.ary
        while a < self.end:
            nm, kind = self.name(a)
            size, nd = self.w(a + 2), self.m[a + 4]
            dims = [self.m[a + 5 + 2 * i] << 8 | self.m[a + 6 + 2 * i] for i in range(nd)][::-1]
            e = a + 5 + 2 * nd
            if kind == "%":
                es = 2
                vals = [self.m[e + 2 * i] << 8 | self.m[e + 2 * i + 1] for i in range((a + size - e) // 2)]
                vals = [v - 65536 if v > 32767 else v for v in vals]
            elif kind == "$":
                es = 3
                vals = [self.text(self.w(e + 3 * i + 1), self.m[e + 3 * i]) for i in range((a + size - e) // 3)]
            else:
                es = 5
                vals = [fl(self.m[e + 5 * i:e + 5 * i + 5]) for i in range((a + size - e) // 5)]
            out.append((e, nm + (kind if kind in "%$" else ""), dims, es, vals))
            if size == 0:
                break
            a += size
        return out

    def listing(self, lo=0, hi=65535):
        out, a = [], self.txt
        while True:
            nxt = self.w(a)
            if nxt == 0 or nxt <= a:
                break
            ln, s, i = self.w(a + 2), "", a + 4
            while self.m[i]:
                c = self.m[i]
                s += (" " + self.tok[c - 0x80] + " ") if 0x80 <= c < 0x80 + len(self.tok) else chr(c & 0x7F)
                i += 1
            if lo <= ln <= hi:
                out.append("%d %s" % (ln, s))
            a = nxt
        return out


def live(slug, route):
    """Run SLUG to the end of ROUTE; return a Basic over its memory as the program sees it."""
    sys.path.insert(0, HERE)
    import emu as E
    game = E.Game(slug)
    e, toks, _ = E.start(game, route)
    E.play(e, game, toks)
    mem = bytearray(e.peek(0, 0xC000))
    e.close()
    return Basic(mem, game.platform)


def main():
    a = sys.argv[1:]
    if a[:1] == ["float"] and len(a) == 2:
        print(tofloat(float(a[1])).hex().upper())
        return
    if len(a) < 4 or a[1] != "--route":
        raise SystemExit(__doc__)
    slug, route, cmd, rest = a[0], a[2], a[3], a[4:]
    b = live(slug, route)
    if cmd == "vars":
        for addr, nm, v in b.variables():
            print("%04X %s=%s" % (addr, nm, v))
    elif cmd == "arrays":
        for e, nm, dims, es, vals in b.arrays():
            print("%04X %s%s x%d: %s" % (e, nm, tuple(dims), es, vals[:64]))
    elif cmd == "list":
        lo = int(rest[0]) if rest else 0
        hi = int(rest[1]) if len(rest) > 1 else 65535
        print("\n".join(b.listing(lo, hi)))
    elif cmd == "diff" and rest:
        b2 = live(slug, rest[0])
        old = {nm: (addr, v) for addr, nm, v in b.variables()}
        for addr, nm, v in b2.variables():
            if nm not in old:
                print("%04X %s=%s (new)" % (addr, nm, v))
            elif old[nm][1] != v:
                print("%04X %s: %s -> %s%s" % (addr, nm, old[nm][1], v,
                                                "" if old[nm][0] == addr else " (moved from %04X)" % old[nm][0]))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
