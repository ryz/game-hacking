"""scan.py "ROUTE=v" "ROUTE=v" ... [--size 2] [--lo HEX --hi HEX]: addresses whose LE value equals v after each route."""
import os, sys, struct
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools")); os.chdir(ROOT)
import emu as E
args = sys.argv[1:]
size = 2; lo = 0x100000; hi = 0x1000000
if "--size" in args: i = args.index("--size"); size = int(args[i+1]); del args[i:i+2]
if "--lo" in args: i = args.index("--lo"); lo = int(args[i+1], 16); del args[i:i+2]
if "--hi" in args: i = args.index("--hi"); hi = int(args[i+1], 16); del args[i:i+2]
g = E.Game("shadowcaster")
cand = None
fmt = {1: "<B", 2: "<H", 4: "<I"}[size]
for a in args:
    route, v = a.rsplit("=", 1); v = int(v)
    emu, rest, _ = E.start(g, route)
    E.play(emu, g, rest)
    mem = b""
    base = 0x500
    blocks = []
    for start in list(range(0x500, 0xA0000, 0x10000)) + list(range(lo, hi, 0x10000)):
        n = min(0x10000, (0xA0000 if start < 0xA0000 else hi) - start)
        try: blocks.append((start, emu.peek(start, n)))
        except Exception as ex: print("stop at %X: %s" % (start, ex), file=sys.stderr); break
    hits = set()
    for s, d in blocks:
        for i in range(len(d) - size + 1):
            if struct.unpack_from(fmt, d, i)[0] == v: hits.add(s + i)
    cand = hits if cand is None else cand & hits
    print("%s=%d -> %d candidates" % (route, v, len(cand)))
    emu.close() if hasattr(emu, "close") else None
print(" ".join("%X" % c for c in sorted(cand)[:60]))
