"""WinBack helper: play a route, then commands; prints the tokens it played (pokes included) as one route.

  python3 games/n64/winback/tools/bot.py ROUTE "CMD; CMD; ..." [--png OUT.png] [--model M]
Commands:
  t TOKENS        raw tokens
  kill N [D]      put Jean-Luc D units (default 250) from the character of slot N (1 = first enemy record),
                  facing it, set its life to 1 and fire until it is dead (main set only: pokes)
  face            print the heading measured by a short step forward
  st              print the status (positions and life of slots 0-5)
Character records: 0x1980 bytes apart, x at 80179350, z at 80179358, life at 8017AABB (slot 0 = Jean-Luc).
"""
import sys, os, struct, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'tools'))
import emu as E
X, L, S = 0x80179350, 0x8017AABB, 0x1980
def f32(emu, a): return struct.unpack('>f', bytes(emu.peek(a, 4)))[0]
def pos(emu, k): return f32(emu, X + k * S), f32(emu, X + k * S + 8)
def hgt(emu, k): return f32(emu, X + k * S + 4)
def life(emu, k): return bytes(emu.peek(L + k * S, 1))[0]
def fh(v): return struct.pack('>f', v).hex().upper()
def status(emu):
    return ' '.join('s%d(%d,%d,y%d;%d)' % ((k,) + tuple(int(v) for v in pos(emu, k)) + (int(hgt(emu, k)), life(emu, k))) for k in range(6))
def main():
    a = sys.argv[1:]
    png = model = None
    if '--png' in a: i = a.index('--png'); png = a[i + 1]; del a[i:i + 2]
    if '--model' in a: i = a.index('--model'); model = a[i + 1]; del a[i:i + 2]
    game = E.Game('n64/winback')
    route, cmds = a[0], a[1]
    emu, rest, _ = E.start(game, route, model); E.play(emu, game, rest)
    out = []
    def t(toks):
        tk = E.expand(game, E.split(toks)); E.play(emu, game, tk); out.append(toks)
    head = None
    for c in [c.strip() for c in cmds.split(';') if c.strip()]:
        w = c.split()
        if w[0] == 't': t(w[1])
        elif w[0] == 'st': pass
        elif w[0] == 'face' or w[0] == 'kill':
            if w[0] == 'face':
                x0, z0 = pos(emu, 0); t('up:14,w6'); x1, z1 = pos(emu, 0)
                d = math.hypot(x1 - x0, z1 - z0)
                if d < 5: print('  no movement on the heading step (%.1f)' % d)
                else: head = ((x1 - x0) / d, (z1 - z0) / d)
            if w[0] == 'kill':
                k = int(w[1]); D = float(w[2]) if len(w) > 2 else 250.0
                for n in range(6):
                    x, z = pos(emu, 0); ex, ez = pos(emu, k)
                    d = math.hypot(ex - x, ez - z) or 1.0
                    sx, sz = (ex - x) / d, (ez - z) / d
                    ang = fh(math.atan2(sx, sz))
                    t('poke:%08X=%s,poke:%08X=%s,poke:%08X=%s,poke:%08X=%s,poke:%08X=%s,poke:%08X=%s,poke:%08X=01,r:30,SHOT,r:10' % (
                        X, fh(ex - sx * D), X + 4, fh(hgt(emu, k)), X + 8, fh(ez - sz * D), X + 0x64, ang, X + 0x110, ang, X + 0x114, ang, L + k * S))
                    if life(emu, k) == 0: break
                print('  kill %d: life now %d after %d rounds' % (k, life(emu, k), n + 1))
        print('%-28s %s' % (c[:28], status(emu)))
    if png: open(png, 'wb').write(emu.screen())
    print('ROUTE ' + ','.join(out))
main()
