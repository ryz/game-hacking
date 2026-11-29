# usage: nav.py SESSION X Z [run]  -> prints tokens to face (X,Z) and walk there
import sys, subprocess, math, re
name, tx, tz = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
run = len(sys.argv) > 4 and sys.argv[4] == 'run'
o = subprocess.run(['python3','tools/play.py','status','--name',name],capture_output=True,text=True,cwd='/home/user/game-hacking').stdout
x = int(re.search(r'x=\$([0-9A-F]+)',o).group(1),16); z = int(re.search(r'z=\$([0-9A-F]+)',o).group(1),16)
a = int(re.search(r'angle=\$([0-9A-F]+)',o).group(1),16)
dx, dz = tx-x, tz-z
want = int(round(math.atan2(-dz, dx)/(2*math.pi)*4096)) % 4096
diff = (want - a) % 4096
toks = []
if diff > 2048: n = round((4096-diff)/48); toks.append('left:%d' % n) if n else None
else: n = round(diff/48); toks.append('right:%d' % n) if n else None
dist = math.hypot(dx, dz)
if run: toks.append('square+up:%d' % max(1, round(dist/80)))
else: toks.append('up:%d' % max(1, round(dist/44)))
print(','.join(toks), file=sys.stdout)
print('from', x, z, a, 'dist', int(dist), file=sys.stderr)
