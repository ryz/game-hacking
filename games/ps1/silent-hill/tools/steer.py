"""usage: steer.py CHECKPOINT [--tol N] [--png OUT.png]
Turns a checkpoint route that steers Harry by poking his heading (FACE:xxxx, or poke:800BA032=..,poke:800BA036=..)
into an honest route: every poke is replaced by real turns (left/right held for a measured number of frames,
corrected until the heading is within --tol angle units, default 40 of 4096), the walking tokens stay as they are.
The target is the poked angle; when Harry is more than 0.25 units off the poked route at the start of a short
walk (<= 80 frames), the target points from his actual position to where the poked route ended that segment, so
small errors do not add up. Prints the new route (the checkpoint's own tokens, starting with its @parent) and the end position of
both runs. The parent checkpoint must already be honest (or be converted first). Run from the repo root.
Heading 800BA032 (0 = +z north, 0x400 = +x east; left lowers it), copy 800BA036; x/z 800BA024/2C (Q19.12)."""
import sys, os, re, math, struct
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'tools'))
import emu as E

name = sys.argv[1]
tol = int(sys.argv[sys.argv.index('--tol') + 1]) if '--tol' in sys.argv else 40
png = sys.argv[sys.argv.index('--png') + 1] if '--png' in sys.argv else None
game = E.Game('silent-hill')
cps = {c['name']: c for c in game.checkpoints()}
own = E.split(cps[name]['route'])
assert own[0].startswith('@'), 'checkpoint must start from another'
parent, toks = own[0], own[1:]

# segments: (target angle or None, [tokens]); a segment starts at each heading poke / FACE
segs, cur = [], [None, []]
i = 0
while i < len(toks):
    t = toks[i]
    m = re.match(r'^FACE:([0-9a-fA-F]{4})$', t)
    m2 = re.match(r'^poke:800BA032=([0-9a-fA-F]{4})$', t)
    if m or m2:
        h = (m or m2).group(1)
        ang = int(h[2:4] + h[0:2], 16)
        segs.append(cur)
        cur = [ang, []]
        if m2:      # skip the paired copy poke and the w2
            i += 1
            if i < len(toks) and toks[i].startswith('poke:800BA036='):
                i += 1
            if i < len(toks) and toks[i] == 'w2':
                i += 1
            continue
    else:
        cur[1].append(t)
    i += 1
segs.append(cur)


def ang(emu):
    return struct.unpack('<H', bytes(emu.peek(0x800BA032, 2)))[0] & 0xFFF


def pos(emu):
    x, y, z = struct.unpack('<3i', bytes(emu.peek(0x800BA024, 12)))
    return x, z


def run(emu, tl):
    E.play(emu, game, E.expand(game, tl))


# pass 1: the poked route, end position of each segment
emu, _, _ = E.start(game, parent)
ends = []
for a, tl in segs:
    if a is not None:
        le = '%02x%02x' % (a & 0xff, a >> 8)
        run(emu, ['poke:800BA032=' + le, 'poke:800BA036=' + le, 'w2'])
    run(emu, tl)
    ends.append(pos(emu))
ref_end = pos(emu)
emu.close()


def walk_frames(tl):
    n = 0
    for t in tl:
        m = re.match(r'^(square\+)?up:(\d+)$', t)
        if m:
            n += int(m.group(2))
    return n


# pass 2: honest turns
emu, _, _ = E.start(game, parent)
out = [parent]
for k, (a, tl) in enumerate(segs):
    if a is not None:
        target = a
        x, z = pos(emu)
        ex, ez = ends[k]
        d = math.hypot(ex - x, ez - z) / 4096
        sx, sz = ends[k - 1] if k else (x, z)
        off = math.hypot(sx - x, sz - z) / 4096
        if off > 0.25 and 0 < walk_frames(tl) <= 80 and d > 0.4:
            target = int(round(math.atan2(ex - x, ez - z) / (2 * math.pi) * 4096)) & 0xFFF
        for _ in range(8):
            err = ((target - ang(emu) + 2048) & 0xFFF) - 2048     # >0: turn right (raise)
            if abs(err) <= tol:
                break
            n = max(1, min(60, int(round(abs(err) / 30.0))))
            tok = ('right:%d' if err > 0 else 'left:%d') % n
            run(emu, [tok, 'w4'])
            out += [tok, 'w4']
    run(emu, tl)
    out += tl
end = pos(emu)
if png:
    emu.screen_png(png)
print('ROUTE', ','.join(out))
print('poked end x=%.2f z=%.2f  honest end x=%.2f z=%.2f  flags %08x' % (
    ref_end[0] / 4096, ref_end[1] / 4096, end[0] / 4096, end[1] / 4096,
    struct.unpack('<I', bytes(emu.peek(0x800BCB9C, 4)))[0]))
