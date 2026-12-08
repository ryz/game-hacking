"""WinBack helper: breadth-first survey of a stage with real stick moves (in-process savestates).

  python3 games/n64/winback/tools/bfs.py ROUTE OUTDIR [--cells N] [--cell SIZE] [--box X0,Z0,X1,Z1] [--model M] [--frames N] [--dirs 4|8]
From the end of ROUTE try eight stick directions (45 frames each) from every reached cell; a new cell keeps a
savestate and its route. Writes OUTDIR/cells.txt (`cx,cz | x z | notes | tokens after ROUTE`) and prints an ASCII
map (x right, z down as on the pause map). Notes: `scene` when the game moved him further than a run can,
`stage` when the stage number (80158761) changed, `front` when the front-end state (8011FCA4) became non-zero,
`e:N` the number of live enemy records.
"""
import sys, os, struct, math, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'tools'))
import emu as E
X, L, S = 0x80179350, 0x8017AABB, 0x1980
DIRS = ['up', 'up+right', 'right', 'down+right', 'down', 'down+left', 'left', 'up+left']
def main():
    a = sys.argv[1:]
    opt = {'--cells': '300', '--cell': '200', '--box': '0,0,12000,12000', '--model': 'ntsc-raw', '--frames': '45', '--dirs': '8'}
    for k in list(opt):
        if k in a: i = a.index(k); opt[k] = a[i + 1]; del a[i:i + 2]
    route, out = a[0], a[1]
    os.makedirs(out, exist_ok=True)
    cell = float(opt['--cell']); maxc = int(opt['--cells']); box = [float(v) for v in opt['--box'].split(',')]
    game = E.Game('n64/winback')
    emu, rest, _ = E.start(game, route, opt['--model']); E.play(emu, game, rest)
    def f32(ad): return struct.unpack('>f', bytes(emu.peek(ad, 4)))[0]
    def pos(): return f32(X), f32(X + 8)
    def key(x, z): return (int(round(x / cell)), int(round(z / cell)))
    def flags(d):
        n = []
        if d > 16 * int(opt['--frames']): n.append('scene')
        if bytes(emu.peek(0x80158761, 1))[0] != stage0: n.append('stage')
        if struct.unpack('>I', bytes(emu.peek(0x8011FCA4, 4)))[0]: n.append('front')
        e = sum(1 for k in range(1, 8) if bytes(emu.peek(L + k * S, 1))[0] and abs(f32(X + k * S)) > 1)
        if e: n.append('e:%d' % e)
        return n
    stage0 = bytes(emu.peek(0x80158761, 1))[0]
    x, z = pos(); k0 = key(x, z)
    st = os.path.join(out, 's_%d_%d.state' % k0); emu.save_state(st)
    seen = {k0: (x, z, [], [])}; q = collections.deque([k0])
    log = open(os.path.join(out, 'cells.txt'), 'w')
    while q and len(seen) < maxc:
        k = q.popleft(); x0, z0, toks, _ = seen[k]
        for d in (DIRS if opt['--dirs'] == '8' else DIRS[::2]):
            emu.load_state(os.path.join(out, 's_%d_%d.state' % k))
            mv = '%s:%s,w10' % (d, opt['--frames'])
            E.play(emu, game, E.expand(game, E.split(mv)))
            x, z = pos(); dist = math.hypot(x - x0, z - z0)
            if dist < 80:                          # back to a wall (or blocked): leave the wall with A, try again
                emu.load_state(os.path.join(out, 's_%d_%d.state' % k))
                mv = 'a,w25,' + mv
                E.play(emu, game, E.expand(game, E.split(mv)))
                x, z = pos(); dist = math.hypot(x - x0, z - z0)
            fl = flags(dist)
            if 'scene' in fl:                      # let the scene end, leave the wall
                E.play(emu, game, E.expand(game, E.split('w150,a,w30'))); mv += ',w150,a,w30'; x, z = pos()
            nk = key(x, z)
            if nk in seen or not (box[0] <= x <= box[2] and box[1] <= z <= box[3]): continue
            seen[nk] = (x, z, toks + [mv], fl); q.append(nk)
            emu.save_state(os.path.join(out, 's_%d_%d.state' % nk))
            log.write('%d,%d | %.0f %.0f | %s | %s\n' % (nk[0], nk[1], x, z, ' '.join(fl), ','.join(toks + [mv]))); log.flush()
    xs = [k[0] for k in seen]; zs = [k[1] for k in seen]
    for cz in range(min(zs), max(zs) + 1):
        row = ''
        for cx in range(min(xs), max(xs) + 1):
            c = seen.get((cx, cz))
            row += '.' if not c else 'S' if (cx, cz) == k0 else '!' if 'scene' in c[3] else 'G' if ('stage' in c[3] or 'front' in c[3]) else 'e' if any(f.startswith('e:') for f in c[3]) else '#'
        print('%5d %s' % (cz * cell, row))
    print('x from %d, cell %d; %d cells, %d left in the queue' % (min(xs) * cell, cell, len(seen), len(q)))
main()
