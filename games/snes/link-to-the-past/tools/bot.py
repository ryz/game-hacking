"""Honest walker and fighter for A Link to the Past (capture helper, 2026-12-02).

  python3 games/snes/link-to-the-past/tools/bot.py ROUTE "PLAN" [--png OUT.png] [--map]

Plays ROUTE (e.g. @s_sword), then PLAN, and prints the honest tokens it pressed (no pokes) as one line to
append to ROUTE. PLAN items, separated by ';':
  go X Y        walk to the absolute position (link_x 7E0022, link_y 7E0020; hex or decimal), 8-way, closed loop
                in holds of 4 frames; stops within 2 px or when stuck for 6 holds
  rx X Y        the same in room-local pixels (x & 0x1FF of the current room, dungeons only)
  fight [N]     slash at the nearest active sprite (state 7E0DD0+i == 09, type not in the skip list) until none is
                left or N holds passed (default 300)
  t TOKENS      raw tokens (comma-separated)
  until K F     hold key(s) K (e.g. up, up+left) until the room (7E00A0) or overworld area (7E008A) changes,
                at most F frames, then wait until Link can move (module 07/09, sub 00)
--map prints the room's collision attributes (7F2000, 64x64, BG2) as hex digits (high nibble), Link `L`,
sprites `0-9a-f` by slot, so waypoints can be read off it.
"""
import os, sys
sys.path.insert(0, "/home/user/game-hacking/tools")
os.chdir("/home/user/game-hacking")
import emu as E

GAME = E.Game("link-to-the-past")
SKIP = {0x73, 0x76, 0x72, 0x16, 0x1A, 0xEB, 0xEC, 0xE3, 0xE4, 0xD9, 0xDA, 0xDB, 0xDF, 0xE0, 0xE1, 0xE2, 0x0B}


def rd(emu, a, n=1):
    b = emu.peek(a, n)
    return int.from_bytes(bytes(b), "little")


def pos(emu):
    return rd(emu, 0x7E0022, 2), rd(emu, 0x7E0020, 2)


def sprites(emu):
    out = []
    st = emu.peek(0x7E0DD0, 16); ty = emu.peek(0x7E0E20, 16)
    xl = emu.peek(0x7E0D10, 16); xh = emu.peek(0x7E0D30, 16)
    yl = emu.peek(0x7E0D00, 16); yh = emu.peek(0x7E0D20, 16)
    hp = emu.peek(0x7E0E50, 16)
    for i in range(16):
        if st[i]:
            out.append((i, ty[i], st[i], xh[i] * 256 + xl[i], yh[i] * 256 + yl[i], hp[i]))
    return out


class Bot:
    def __init__(self, route):
        self.emu, rest, self.flat = E.start(GAME, route)
        E.play(self.emu, GAME, rest)
        self.toks = []

    def press(self, tok):
        E.play(self.emu, GAME, E.expand(GAME, E.split(tok)))
        # merge waits and holds of the same keys
        if self.toks and tok.startswith("w") and tok[1:].isdigit() and self.toks[-1].startswith("w") and self.toks[-1][1:].isdigit():
            self.toks[-1] = "w%d" % (int(self.toks[-1][1:]) + int(tok[1:]))
            return
        if self.toks and ":" in tok and "," not in tok:
            k, n = tok.split(":")
            pk = self.toks[-1].split(":")
            if len(pk) == 2 and pk[0] == k and pk[1].isdigit() and n.isdigit():
                self.toks[-1] = "%s:%d" % (k, int(pk[1]) + int(n))
                return
        self.toks.append(tok)

    def keys_to(self, tx, ty, dead=2):
        x, y = pos(self.emu)
        ks = []
        if ty < y - dead: ks.append("up")
        if ty > y + dead: ks.append("down")
        if tx < x - dead: ks.append("left")
        if tx > x + dead: ks.append("right")
        return ks

    def go(self, tx, ty, limit=400, cut=0):
        stuck, last = 0, None
        for _ in range(limit):
            ks = self.keys_to(tx, ty)
            if not ks:
                return True
            self.press("%s:4" % "+".join(ks))
            if rd(self.emu, 0x7E0011) != 0 or rd(self.emu, 0x7E0010) not in (7, 9):
                self.settle_ctl()
                stuck, last = 0, None
                continue
            p = pos(self.emu)
            if p == last:
                stuck += 1
                if stuck >= 6 and cut > 0:
                    cut -= 1
                    k = ks[-1] if len(ks) == 1 else ks[0]
                    self.press(k + ":1"); self.press("b:4"); self.press("w20")
                    stuck = 0
                    continue
                if stuck >= 6:
                    print("  stuck at %04x %04x going to %04x %04x" % (p + (tx, ty)))
                    return False
            else:
                stuck = 0
            last = p
        return False

    def fight(self, limit=300):
        for _ in range(limit):
            x, y = pos(self.emu)
            foes = [s for s in sprites(self.emu) if s[2] == 9 and s[1] not in SKIP]
            if not foes:
                return True
            i, ty, st, sx, sy, hp = min(foes, key=lambda s: abs(s[3] - x) + abs(s[4] - y))
            dx, dy = sx - x, sy - y
            if abs(dx) > abs(dy):
                face = "right" if dx > 0 else "left"
                if abs(dy) > 8:
                    self.press(("down" if dy > 0 else "up") + ":4"); continue
                if abs(dx) > 26:
                    self.press(face + ":4"); continue
            else:
                face = "down" if dy > 0 else "up"
                if abs(dx) > 8:
                    self.press(("right" if dx > 0 else "left") + ":4"); continue
                if abs(dy) > 26:
                    self.press(face + ":4"); continue
            self.press(face + ":1")
            self.press("b:4")
            self.press("w14")
        return False

    def settle_ctl(self):
        w = 0
        while w < 900:
            m, s = rd(self.emu, 0x7E0010), rd(self.emu, 0x7E0011)
            if m in (7, 9) and s == 0:
                break
            self.press("w10"); w += 10

    def until(self, keys, frames):
        a0, r0 = rd(self.emu, 0x7E008A), rd(self.emu, 0x7E00A0, 2)
        n = 0
        while n < frames:
            self.press("%s:4" % keys); n += 4
            if rd(self.emu, 0x7E008A) != a0 or rd(self.emu, 0x7E00A0, 2) != r0:
                break
        w = 0
        while w < 600:
            m, s = rd(self.emu, 0x7E0010), rd(self.emu, 0x7E0011)
            if m in (7, 9) and s == 0:
                break
            self.press("w10"); w += 10
        self.press("w10")

    def report(self):
        e = self.emu
        x, y = pos(e)
        print("pos x=%04x y=%04x room=%04x area=%02x mod=%02x/%02x hp=%d/%d keys=%02x" % (
            x, y, rd(e, 0x7E00A0, 2), rd(e, 0x7E008A), rd(e, 0x7E0010), rd(e, 0x7E0011),
            rd(e, 0x7EF36D), rd(e, 0x7EF36C), rd(e, 0x7EF36F)))
        for s in sprites(e):
            print("  sprite %x type %02x state %02x x=%04x y=%04x hp=%d" % s)

    def amap(self):
        e = self.emu
        a = e.peek(0x7F2000, 0x1000)
        x, y = pos(e)
        lx, ly = ((x & 0x1FF) + 8) >> 3, ((y & 0x1FF) + 12) >> 3
        sp = {}
        for s in sprites(e):
            sp[(((s[3] & 0x1FF) + 8) >> 3, ((s[4] & 0x1FF) + 8) >> 3)] = "%x" % s[0]
        print("    " + "".join("%d" % (c // 8) if c % 8 == 0 else " " for c in range(64)))
        for r in range(64):
            row = []
            for c in range(64):
                if (c, r) == (lx, ly): row.append("L")
                elif (c, r) in sp: row.append(sp[(c, r)].upper() if False else "*")
                else:
                    v = a[r * 64 + c]
                    row.append("." if v == 0 else "#" if v == 1 else "o" if v < 0x10 else "%x" % (v >> 4))
            print("%3d %s" % (r * 8, "".join(row)))


def num(s):
    return int(s, 16) if s.lower().startswith("0x") or any(c in "abcdef" for c in s.lower()) else int(s)


def main():
    args = sys.argv[1:]
    png = None
    if "--png" in args:
        i = args.index("--png"); png = args[i + 1]; del args[i:i + 2]
    show = "--map" in args
    if show: args.remove("--map")
    route, plan = args[0], (args[1] if len(args) > 1 else "")
    b = Bot(route)
    for item in [p.strip() for p in plan.split(";") if p.strip()]:
        w = item.split()
        if w[0] == "go":
            b.go(num(w[1]), num(w[2]))
        elif w[0] == "goc":
            b.go(num(w[1]), num(w[2]), cut=4)
        elif w[0] == "rx":
            x, y = pos(b.emu)
            b.go((x & ~0x1FF) + num(w[1]), (y & ~0x1FF) + num(w[2]))
        elif w[0] == "fight":
            ok = b.fight(int(w[1]) if len(w) > 1 else 300)
            print("  fight", "done" if ok else "not done")
        elif w[0] == "t":
            for t in E.split(w[1]):
                b.press(t)
        elif w[0] == "until":
            b.until(w[1], int(w[2]))
        else:
            raise SystemExit("unknown plan item %r" % item)
        x, y = pos(b.emu)
        print("  after %-24s x=%04x y=%04x hp=%d room=%04x" % (item[:24], x, y, rd(b.emu, 0x7EF36D), rd(b.emu, 0x7E00A0, 2)))
    b.report()
    if show:
        b.amap()
    if png:
        os.makedirs(os.path.dirname(png) or ".", exist_ok=True)
        b.emu.screen_png(png)
        print("png", png)
    print("TOKENS " + ",".join(b.toks))


if __name__ == "__main__":
    main()
