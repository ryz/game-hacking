"""Usage: WX=1 WY=0 python3 games/nes/little-samson/tools/bot.py ROUTE STEPS HPADDR(hex, 97 Samson 98 Kikira 99 Gamm 9a K.O.) OUT.txt
Greedy honest walker: from a route, repeatedly try candidate token groups, keep the one that gets furthest
right (X = $2F*256+$2E+$5B) without losing a life; small penalty for damage. Prints the full route."""
import sys, os, json
sys.path.insert(0, "/home/user/game-hacking/tools")
os.chdir("/home/user/game-hacking")
import emu as E

game = E.Game("little-samson")
route = sys.argv[1]; steps = int(sys.argv[2]); hpaddr = int(sys.argv[3], 16) if len(sys.argv) > 3 else 0x97
out = sys.argv[4] if len(sys.argv) > 4 else "work/plan/little-samson/bot/route.txt"
CANDS = ["right:24", "a+right:16,right:8", "a+right:36,right:4", "b:4,w4,right:16", "a+right:36,b+right:4,right:12",
         "a:30,w10", "right:12,a+right:30", "left:10,a+right:40", "w20", "a+right:24,a+right:16", "a+right:14,right:10", "a+left:14,left:10", "a:14,w10", "a+right:14", "a+left:14", "left:24", "a+right:14,right:6,a+right:14,right:6", "a+left:14,left:6,a+left:14,left:6", "a+right:14,up+right:10", "a+left:14,up+left:10"]

WX = float(os.environ.get("WX", "1")); WY = float(os.environ.get("WY", "0"))
def x(emu):
    b = emu.peek(0x2E, 2); v = emu.peek(0x32, 2)
    return int(WX * (b[1] * 256 + b[0] + emu.peek(0x5B, 1)[0]) + WY * (v[1] * 256 + v[0] + emu.peek(0x59, 1)[0]))

emu, rest, flat = E.start(game, route)
E.play(emu, game, rest)
toks = []
tmp = out + ".state"
best_x = x(emu)
for i in range(steps):
    emu.save_state(tmp)
    lives0 = emu.peek(0x91, 1)[0]; hp0 = emu.peek(hpaddr, 1)[0]; lvl0 = emu.peek(0x3F, 1)[0]
    res = []
    for c in CANDS:
        emu.load_state(tmp)
        t = E.expand(game, E.split(c))
        E.play(emu, game, t)
        # look ahead a bit (no input) to see a pending death
        emu.save_state(tmp + "2")
        E.play(emu, game, ["w30"])
        dead = emu.peek(0x91, 1)[0] < lives0 or emu.peek(hpaddr, 1)[0] == 0
        hp = emu.peek(hpaddr, 1)[0]
        emu.load_state(tmp + "2")
        sc = x(emu) - (1000 if dead else 0) - 25 * max(0, hp0 - hp)
        if emu.peek(0x3F, 1)[0] != lvl0:
            sc += 5000
        res.append((sc, c))
    res.sort(key=lambda r: -r[0])
    sc, c = res[0]
    emu.load_state(tmp)
    E.play(emu, game, E.expand(game, E.split(c)))
    toks.append(c)
    print(i, c, x(emu), "hp", emu.peek(hpaddr, 1)[0], "lives", emu.peek(0x91, 1)[0], "lvl", hex(emu.peek(0x3F,1)[0]), flush=True)
open(out, "w").write(route + "," + ",".join(toks) + "\n")
emu.screen_png(out.replace(".txt", ".png"))
