"""usage: nav.py ROUTE "PLAN" [--png OUT.png] [--tol N]
Plays ROUTE (e.g. @cafe), then the PLAN and prints the honest tokens that did it (real turns and walks, no pokes):
PLAN is a list separated by ';' of
  go X Z      turn towards the point (x/z in game units, 4096 = 1.0) and walk there (run while > 0.5 away),
              re-aiming every few steps, until within 0.15 or no more progress
  face ANG    turn on the spot to the heading ANG (hex, 0 north +z, 400 east +x, 800 south, C00 west)
  t TOKENS    raw tokens (comma-separated), e.g. `t cross,w60,cross,w60`
Turns: left lowers the heading. A press that does not move the heading (a message is still closing) is followed
by w10 and tried again. Prints `ROUTE <tokens>` (to append to ROUTE) and the end position/heading/inventory.
Run from the repo root. One PS1 process."""
import sys, os, math, struct
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'tools'))
import emu as E

route, plan = sys.argv[1], sys.argv[2]
png = sys.argv[sys.argv.index('--png') + 1] if '--png' in sys.argv else None
tol = int(sys.argv[sys.argv.index('--tol') + 1]) if '--tol' in sys.argv else 20
game = E.Game('silent-hill')
emu, rest, _ = E.start(game, route)
E.play(emu, game, rest)
out = []


def run(tl):
    E.play(emu, game, E.expand(game, tl))
    out.extend(tl)


def ang():
    return struct.unpack('<H', bytes(emu.peek(0x800BA032, 2)))[0] & 0xFFF


def pos():
    x, y, z = struct.unpack('<3i', bytes(emu.peek(0x800BA024, 12)))
    return x / 4096.0, z / 4096.0


def turn(target, tl=None):
    tl = tl or tol
    for _ in range(20):
        err = ((target - ang() + 2048) & 0xFFF) - 2048
        if abs(err) <= tl:
            return True
        a0 = ang()
        n = max(1, min(60, int(round(abs(err) / 34.0))))
        run([('right:%d' if err > 0 else 'left:%d') % n, 'w4'])
        if ang() == a0:
            run(['w10'])
    return False


def aim(x, z):
    px, pz = pos()
    return int(round(math.atan2(x - px, z - pz) / (2 * math.pi) * 4096)) & 0xFFF


for item in [p.strip() for p in plan.split(';') if p.strip()]:
    op, _, arg = item.partition(' ')
    if op == 'face':
        turn(int(arg, 16))
    elif op == 't':
        run(arg.split(','))
    elif op == 'go':
        x, z = map(float, arg.split())
        best, stall = 1e9, 0
        for _ in range(80):
            px, pz = pos()
            d = math.hypot(x - px, z - pz)
            if d < 0.15:
                break
            if d > best - 0.01:
                stall += 1
                if stall >= 3:
                    break
            else:
                stall = 0
            best = min(best, d)
            turn(aim(x, z), 80)
            if d > 1.5:
                run(['square+up:12', 'w6'])
            elif d > 0.5:
                run(['square+up:6', 'w6'])
            else:
                run(['up:%d' % max(6, min(30, int(d * 60))), 'w6'])
    else:
        raise SystemExit('unknown plan item %r' % item)
    px, pz = pos()
    print('after [%d] %-28s x=%.2f z=%.2f angle=%03x ev1=%08x maps=%08x inv=%s' % (len(out), item[:28], px, pz, ang(),
          struct.unpack('<I', bytes(emu.peek(0x800BCBA0, 4)))[0], struct.unpack('<I', bytes(emu.peek(0x800BCB98, 4)))[0],
          bytes(emu.peek(0x800BCA34, 20)).hex()))
if png:
    emu.screen_png(png)
x, z = pos()
print('ROUTE', ','.join(out))
print('end x=%.2f z=%.2f angle=%03x room=%02x events=%08x/%08x inv=%s' % (
    x, z, ang(), emu.peek(0x800BCAD9, 1)[0], struct.unpack('<I', bytes(emu.peek(0x800BCB9C, 4)))[0],
    struct.unpack('<I', bytes(emu.peek(0x800BCBA0, 4)))[0], bytes(emu.peek(0x800BCA34, 32)).hex()))
