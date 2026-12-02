"""Honest first fight for the start set: from a route, walk a repeating step pattern on the overworld and report
after how many steps a monster appears (AF, the monster flag at 0x09A7, turns non-zero). Questron rolls its
monsters with Applesoft RND once per step, so the step count decides, not the waits.
Usage: python3 games/apple2/questron/tools/fightscan.py @s_outside "down,w60" "right,w60;left,w60" [MAXSTEPS]
The first pattern is played once, the second repeats. Prints the route that ends on the first monster."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "tools"))
import emu as E
game = E.Game("apple2/questron")
base, pre, pat = sys.argv[1], sys.argv[2], sys.argv[3].split(";")
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 80
emu, rest, _ = E.start(game, base); E.play(emu, game, rest)
toks = [t for t in pre.split(",") if t]
E.play(emu, game, E.expand(game, toks))
for i in range(mx):
    s = pat[i % len(pat)].split(",")
    E.play(emu, game, E.expand(game, s)); toks += s
    af = emu.peek(0x09A7, 1)[0]
    x, y = emu.peek(0x1745, 1)[0], emu.peek(0x1746, 1)[0]
    if af:
        print("monster after", i + 1, "steps at", x, y, "af byte", hex(af))
        print("ROUTE", base + "," + ",".join(toks)); break
else:
    print("no monster in", mx, "steps; at", x, y)
