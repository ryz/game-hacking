"""Find overworld squares whose surroundings are mostly one terrain (for plain environment views).
Usage: python3 games/apple2/questron/tools/terrainspots.py @checkpoint   (overworld loaded)
Prints, per terrain, the best few centres (x, y, share of the 9 x 7 window) and the AT macro arguments."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "tools"))
import emu as E, basicvars as B
game = E.Game("apple2/questron")
emu, rest, _ = E.start(game, sys.argv[1]); E.play(emu, game, rest)
m = emu.peek(0x4000, 55 * 110)
sq = lambda x, y: (m[55 * y + x // 2] >> 4) if x % 2 == 0 else (m[55 * y + x // 2] & 15)
names = {1: "grass", 2: "jungle", 3: "mountain", 4: "swamp", 14: "fog", 0: "water"}
for t, n in names.items():
    best = []
    for y in range(5, 105):
        for x in range(6, 104):
            if sq(x, y) != t: continue
            c = sum(sq(x + i, y + j) == t for i in range(-4, 5) for j in range(-3, 4))
            best.append((c, x, y))
    best.sort(reverse=True)
    out = []
    for c, x, y in best:
        if all(abs(x - a) + abs(y - b) > 12 for _, a, b in out): out.append((c, x, y))
        if len(out) == 3: break
    for c, x, y in out:
        print(n, x, y, c, "AT:%s:%s:%02X:%02X" % (B.tofloat(x).hex().upper(), B.tofloat(y + 1).hex().upper(), x, y + 1), "then up")
