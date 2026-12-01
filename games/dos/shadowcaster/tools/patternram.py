"""pattern.py "ROUTE=v" ...: byte addresses (1MB-4MB and conventional) whose value equals v after each route (v = byte, or * for 'any but differs from previous')."""
import os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")); sys.path.insert(0, os.path.join(ROOT, "tools")); os.chdir(ROOT)
import emu as E
g = E.Game("shadowcaster")
snaps = []; want = []
for a in sys.argv[1:]:
    r, v = a.rsplit("=", 1)
    emu, rest, _ = E.start(g, r); E.play(emu, g, rest)
    snaps.append(b"".join(emu.peek(s, 0x10000) for s in range(0x100000, 0x400000, 0x10000)))
    want.append(v)
res = []
for i in range(len(snaps[0])):
    ok = True
    for k, (s, v) in enumerate(zip(snaps, want)):
        if v == "*":
            if k == 0 or s[i] == snaps[k-1][i]: ok = False; break
        elif s[i] != int(v, 0): ok = False; break
    if ok: res.append(i + 0x100000)
print(len(res)); print(" ".join("%X" % a for a in res[:100]))
