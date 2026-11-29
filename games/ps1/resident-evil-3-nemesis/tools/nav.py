"""usage: nav.py SESSION X Z [run]  -> prints the turn and walk tokens that face Jill toward (X, Z) and walk there.
Reads x, z, angle from `play.py status` (game.json "ram" watches; angle 0-4095, unmasked: only the low 12 bits
count). Forward = (cos a, -sin a) with a = angle * 2pi / 4096 (as in RE1; x verified in RE3: angle 0x800 walks
toward -x). Turn speed and walk speed are measured per call; adjust TURN/WALK/RUN if a route overshoots.
Copied from games/ps1/resident-evil-directors-cut-dual-shock/tools/nav.py."""
import sys, subprocess, math, re
TURN, WALK, RUN = 34, 39, 80   # units per frame (RE3: left lowers the angle ~34 a frame, right raises it; walk ~39)
name, tx, tz = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
run = len(sys.argv) > 4 and sys.argv[4] == 'run'
o = subprocess.run(['python3', 'tools/play.py', 'status', '--name', name], capture_output=True, text=True,
                   cwd='/home/user/game-hacking').stdout
s16 = lambda v: v - 0x10000 if v >= 0x8000 else v
x = s16(int(re.search(r'x=\$([0-9A-F]+)', o).group(1), 16)); z = s16(int(re.search(r'z=\$([0-9A-F]+)', o).group(1), 16))
a = int(re.search(r'angle=\$([0-9A-F]+)', o).group(1), 16) & 0xfff
dx, dz = tx - x, tz - z
want = int(round(math.atan2(-dz, dx) / (2 * math.pi) * 4096)) % 4096
diff = (want - a) % 4096
toks = []
if diff > 2048:
    n = round((4096 - diff) / TURN); toks.append('left:%d' % n) if n else None
else:
    n = round(diff / TURN); toks.append('right:%d' % n) if n else None
dist = math.hypot(dx, dz)
toks.append('square+up:%d' % max(1, round(dist / RUN)) if run else 'up:%d' % max(1, round(dist / WALK)))
print(','.join(toks))
print('from', x, z, a, 'dist', int(dist), file=sys.stderr)
