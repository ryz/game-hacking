"""usage: explore.py CHECKPOINT [MAXNODES] [CELL_HEX] [RUN_FRAMES] [--out DIR]
Breadth-first walk over the floor from a checkpoint: from each reached cell Harry is turned to 8 headings
(angle poked at 800BA032/800BA036), runs 48 frames (square+up) and the new position (800BA024 x, 800BA02C z,
Q19.12) is read back. Cells are CELL units wide (default 0x2000). Prints an ASCII map (x to the right, z up;
S = start, # = reached) and writes DIR/cells.txt (cell, x, z, route from the checkpoint) so any cell can be
reached as a route: `@CHECKPOINT,<route>`. Also notes moves where the game took control (position kept
changing for 60 frames after release: a scripted scene) as `!` on the map, and cells where the event flags at 800BCB9C changed as `*` (listed at the end).
--act: after each move press cross and list the moves that changed the save data (800BCA34 +0x240: items, maps, event flags) and which bytes.
Run from the repo root. One PS1 process (about 2 GB)."""
import sys, os, zlib, struct
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'tools'))
import emu as E

args = [a for a in sys.argv[1:] if not a.startswith('--')]
out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'work/scout/silent-hill/explore'
cp = args[0]
maxn = int(args[1]) if len(args) > 1 else 200
cell = int(args[2], 16) if len(args) > 2 else 0x2000
runf = int(args[3]) if len(args) > 3 else 48
os.makedirs(out, exist_ok=True)
game = E.Game('silent-hill')
emu, rest, base = E.start(game, '@' + cp)


def pos():
    x, y, z = struct.unpack('<3i', bytes(emu.peek(0x800BA024, 12)))
    return x, y, z


def snap():
    return zlib.compress(emu.c.serialize(), 1)


def load(s):
    emu.c.unserialize(zlib.decompress(s))


def run(toks):
    for t in E.expand(game, E.split(toks)):
        E.step(emu, game, t)


x0, y0, z0 = pos()
key = lambda x, z: (x // cell, z // cell)
start = key(x0, z0)
seen = {start: ('', x0, y0, z0)}
scripted = set()
newflags = {}
act = '--act' in sys.argv
found = []
flag0 = struct.unpack('<I', bytes(emu.peek(0x800BCB9C, 4)))[0]
queue = [(start, snap(), '')]
while queue and len(seen) < maxn:
    k, st, route = queue.pop(0)
    for h in range(8):
        a = h * 0x200
        le = '%02x%02x' % (a & 0xff, a >> 8)
        toks = 'poke:800BA032=%s,poke:800BA036=%s,w2,square+up:%d,w10' % (le, le, runf)
        load(st)
        run(toks)
        x, y, z = pos()
        run('w20')
        x2, y2, z2 = pos()
        here = snap()
        if act:
            inv0 = bytes(emu.peek(0x800BCA34, 0x240))
            run('cross,w60,cross,w60,cross,w60')
            inv1 = bytes(emu.peek(0x800BCA34, 0x240))
            if inv1 != inv0:
                offs = ','.join('%X' % (0x800BCA34 + i) for i in range(len(inv0)) if inv0[i] != inv1[i])
                found.append(('%s %s' % (key(x2, z2), offs), (route + ',' if route else '') + toks + ',w20,cross,w60,cross,w60,cross,w60'))
        nk = key(x2, z2)
        r = (route + ',' if route else '') + toks + ',w20'
        if abs(x2 - x) + abs(z2 - z) > 0x800:
            scripted.add(nk)
        fl = struct.unpack('<I', bytes(emu.peek(0x800BCB9C, 4)))[0]
        if fl != flag0:
            newflags.setdefault(nk, fl)
        if nk not in seen:
            seen[nk] = (r, x2, y2, z2)
            queue.append((nk, here, r))
xs = [k[0] for k in seen]; zs = [k[1] for k in seen]
lines = []
for cz in range(max(zs), min(zs) - 1, -1):
    row = ''
    for cx in range(min(xs), max(xs) + 1):
        c = (cx, cz)
        row += 'S' if c == start else '*' if c in newflags else '!' if c in scripted else '#' if c in seen else '.'
    lines.append('%6d %s' % (cz, row))
print('x cells %d..%d (cell 0x%x), z cells %d..%d, %d reached, queue left %d' % (min(xs), max(xs), cell, min(zs), max(zs), len(seen), len(queue)))
print('\n'.join(lines))
shown = set()
for k, fl in sorted(newflags.items()):
    if fl in shown:
        continue
    shown.add(fl)
    print('event flags %08x -> %08x at cell %s: %s' % (flag0, fl, k, 'route in cells.txt'))
for k, r in found:
    print('inventory changed by cross at cell %s: %s' % (k, r))
with open(os.path.join(out, 'cells.txt'), 'w') as f:
    for k, (r, x, y, z) in sorted(seen.items()):
        f.write('%d,%d | x=%d y=%d z=%d | %s\n' % (k[0], k[1], x, y, z, r))
