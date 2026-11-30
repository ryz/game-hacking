#!/usr/bin/env python3
"""Fire Emblem turn routes by cursor tracking (capture 2026-11-30). Prints tokens; paste them into play.py do or a route.
python3 fe2.py CY.CX "UY.UX:path:cmd" ... [end]
CY.CX = cursor at the start (turn start: Mars's square). Unit given by its square; path u2l1...;
cmd = stand | atk[r*] (r = next target) | visit | none. The cursor ends on the unit's new square.
"""
import sys, re
D = {'u': 'up', 'd': 'down', 'l': 'left', 'r': 'right'}
cy, cx = map(int, sys.argv[1].split('.'))
out = []
def go(dy, dx):
    t = []
    t += [("down" if dy > 0 else "up") + ",w20"] * abs(dy)
    t += [("right" if dx > 0 else "left") + ",w20"] * abs(dx)
    return t
for arg in sys.argv[2:]:
    if arg == 'end':
        out.append("select,w60" + ",down,w30" * 5 + ",a,w60,w1800"); continue
    u, path, cmd = arg.split(':')
    uy, ux = map(int, u.split('.'))
    t = go(uy - cy, ux - cx) + ["a,w60,settle,w30"]
    mv = re.findall(r'([udlr])(\d+)', path)
    if mv: t.append("%s,w30" % D[mv[0][0]])   # the first press only closes the unit window
    for d, n in mv:
        t += ["%s,w30" % D[d]] * int(n)
        if d == 'u': uy -= int(n)
        if d == 'd': uy += int(n)
        if d == 'l': ux -= int(n)
        if d == 'r': ux += int(n)
    t.append("a,w60,settle")
    if cmd == 'stand': t.append("down,w30,down,w30,down,w30,a,w60,settle")
    elif cmd.startswith('atk'):
        t.append("a,w60,a,w60" + ",right,w20" * cmd.count('r') + ",a,w60,w600" + ",a,w150" * 6 + ",b,w40,b,w40")
    cy, cx = uy, ux
    out.append(",".join(t))
print("b,w30," + ",".join(out))
