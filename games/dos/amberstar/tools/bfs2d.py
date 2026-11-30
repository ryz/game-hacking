"""python3 games/dos/amberstar/tools/bfs2d.py ROUTE [MAXNODES]: breadth-first over a 2D Amberstar map with savestates; prints reachable map,
exits, and any square where the screen panel changed (popup/fight)."""
import os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "tools"))
import emu as E
from collections import deque
g = E.Game("dos/amberstar")
m, rest, _ = E.start(g, sys.argv[1]); E.play(m, g, rest + ["w30"])
lim = int(sys.argv[2]) if len(sys.argv) > 2 else 300
def pos():
    b = m.peek(0x1f974, 0x1c); return b[4], b[5], b[0x1a]
home = pos(); tmp = tempfile.mkdtemp()
BOX = (205, 145, 310, 195); panel = m.image().convert("RGB").crop(BOX).tobytes()
D = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
st = {home[:2]: os.path.join(tmp, "h.st")}; m.save_state(st[home[:2]])
q = deque([home[:2]]); seen = {home[:2]}; n = 0
while q and n < lim:
    p = q.popleft()
    for d, (dx, dy) in D.items():
        t = (p[0] + dx, p[1] + dy)
        if t in seen: continue
        m.load_state(st[p]); E.play(m, g, ["w4", d, "w30"]); n += 1
        now = pos()
        if now[2] != home[2] or abs(now[0]-p[0]) + abs(now[1]-p[1]) > 1:
            print("exit", p, d, now); m.image().save(os.path.join("work/scout/amberstar", "x_%d_%d_%s.png" % (p + (d,)))); seen.add(t); continue
        if m.image().convert("RGB").crop(BOX).tobytes() != panel:
            print("event", p, d, now); m.image().save(os.path.join("work/scout/amberstar", "e_%d_%d_%s.png" % (p + (d,)))); seen.add(t); continue
        if now[:2] == t:
            seen.add(t); st[t] = os.path.join(tmp, "%d_%d.st" % t); m.save_state(st[t]); q.append(t)
xs = [s[0] for s in seen]; ys = [s[1] for s in seen]
for y in range(min(ys), max(ys)+1):
    print("%2d " % y + "".join("@" if (x, y) == home[:2] else "." if (x, y) in st else "?" if (x, y) in seen else " " for x in range(min(xs), max(xs)+1)))
print("x0", min(xs), "nodes", n)
