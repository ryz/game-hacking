"""track.py ROUTE "TOKS" N [lo hi]: play ROUTE, then TOKS N times; print int32 addresses (1MB-16MB) whose value
stays in [lo,hi], changes at least twice and never increases."""
import os, sys, struct
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")); sys.path.insert(0, os.path.join(ROOT, "tools")); os.chdir(ROOT)
import emu as E
route, toks, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
lo, hi = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1, 200)
g = E.Game("shadowcaster")
emu, rest, _ = E.start(g, route); E.play(emu, g, rest)
def snap():
    out = []
    for s in range(0x100000, 0x400000, 0x10000):
        out.append(emu.peek(s, 0x10000))
    return b"".join(out)
import array
snaps = [snap()]
for i in range(n):
    E.play(emu, g, E.expand(g, E.split(toks))); snaps.append(snap())
res = []
for off in range(0, len(snaps[0]) - 4, 1):
    vals = [struct.unpack_from("<i", s, off)[0] for s in snaps]
    if not all(lo <= v <= hi for v in vals): continue
    ch = sum(1 for a, b in zip(vals, vals[1:]) if a != b)
    if ch >= 2 and all(b <= a for a, b in zip(vals, vals[1:])):
        res.append((0x100000 + off, vals))
for a, v in res[:80]: print("%X" % a, v)
print(len(res), "hits")
