"""Shared walker: steer a character by its position and heading in RAM, or survey an area (backlog, asked 3 times:
Amberstar DOS, Silent Hill PS1 scout and capture). Set up per game by game.json "walk" (below).

  python3 tools/walk.py SLUG go ROUTE "PLAN" [--png OUT.png]
      Plays ROUTE (e.g. @cafe), then PLAN, and prints the honest tokens that did it (real turns and steps, no
      pokes) as `ROUTE <tokens>`: append them to ROUTE in a checkpoint or a shot. PLAN items, separated by ';':
        go X Z     walk to the point (game units: RAM value / "unit"); tank: turn towards it, run while far,
                   walk when near, re-aim, stop within "near" or when no progress; grid: step along x, then z
        face A     tank: turn on the spot to heading A (RAM units, hex; 0 = the direction of +z)
        t TOKENS   raw tokens (comma-separated), e.g. `t cross,w60`
  python3 tools/walk.py SLUG map ROUTE [--cells N] [--cell SIZE] [--act] [--poke] [--out DIR]
      Breadth-first survey from ROUTE: from every reached cell try each move (tank: 8 headings, then run
      "steps" frames; grid: each step token), read the position back, keep a savestate per new cell. Prints an
      ASCII map (x right, z up; S start, # reached, * a "watch" value changed, ! the game moved the character
      by itself: a scripted scene) and writes OUT/cells.txt: `cx,cz | x=.. z=.. | route` (route from ROUTE).
      --act presses "act" after each move and lists moves that changed the "diff" block (items, maps, flags).
      --poke (tank, needs "face_poke"): set the heading by poke instead of turning: faster, but the routes in
      cells.txt are then not honest (fine for main-set warps, not for start sets).

game.json "walk" (watch names refer to game.json "ram" entries: addr, size; values in the platform's byte order,
"fmt": "le"/"be" overrides it, "fmt": "float" reads a 4- or 8-byte IEEE float, as N64 games keep positions):
  {"mode": "tank", "x": "x", "z": "z", "angle": "angle", "signed": true, "unit": 4096, "circle": 4096,
   "run": "square+up", "walk": "up", "left": "left", "right": "right", "near": 0.15,
   "steps": 48, "cell": 2, "watch": ["events"], "act": "cross,w60,cross,w60",
   "diff": {"addr": "800BCA34", "size": 576}, "face_poke": ["800BA032", "800BA036"]}
  {"mode": "grid", "x": "x", "z": "y", "moves": {"up": [0, -1], "down": [0, 1], "left": [-1, 0], "right": [1, 0]},
   "after": "w20"}
  {"mode": "stick", "x": "x", "z": "z", "near": 30, "hold": 12, "slow": 40, "rest": "w8", "cell": 200, "steps": 30}
      an analog stick that moves the character relative to the camera (N64 3D games; tokens `up`, `up40+right20`).
      go: push "hold" frames, read the position back, and when the heading has become steady work out how
      stick directions map to world directions (characters start late and turn gradually, and the camera
      swings behind them), aim the next push; full tilt while far, "slow" tilt and a "rest" before each push
      within five times "near". The first go measures whether the world is mirrored against the stick (pushes
      up, then right, each until steady) unless "flip" (true/false) says so. map: eight stick directions per
      cell.
Turn rate and direction are measured on the first turn (one press, heading read back), never assumed. A turn press
the game ignores (a message still closing) is retried after w10. One emulator process (PS1: about 2 GB)."""
import math, os, sys, tempfile, zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def split(s):
    return [t.strip() for t in s.split(",") if t.strip()]


class Walker:
    """The walking logic, independent of the emulator: `emu` needs peek(addr, n), poke(addr, data),
    save_state(path), load_state(path); `play(tokens)` plays a token list on it."""

    def __init__(self, emu, play, cfg, ram):
        self.emu, self._play, self.cfg = emu, play, dict(cfg)
        self.mode = self.cfg.get("mode", "tank")
        if self.mode not in ("tank", "grid", "stick"):
            raise SystemExit('game.json "walk" "mode" must be tank, grid or stick')
        self.endian = "big" if getattr(emu, "ENDIAN", "le") == "be" else "little"
        self.rot = None                       # stick mode: world heading of "stick up" (radians), measured
        self.sign = {True: -1, False: 1}.get(self.cfg.get("flip"))
        self.ram = ram
        for k in ("x", "z") + (("angle",) if self.mode == "tank" else ()):
            if self.cfg.get(k, k) not in ram:
                raise SystemExit('game.json "walk" "%s": no "ram" entry named %r' % (k, self.cfg.get(k, k)))
        self.unit = float(self.cfg.get("unit", 1))
        self.circle = int(self.cfg.get("circle", 4096))
        self.rate = None                      # heading units per frame of "right" (sign included), measured
        self.out = []

    # ---- reading
    def value(self, name, signed=None):
        r = self.ram[name]
        b = bytes(self.emu.peek(int(r["addr"], 16), int(r.get("size", 1))))
        fmt = r.get("fmt")
        endian = {"le": "little", "be": "big"}.get(fmt, self.endian)
        if fmt == "float":
            import struct
            return struct.unpack(("<" if endian == "little" else ">") + ("f" if len(b) == 4 else "d"), b)[0]
        return int.from_bytes(b, endian, signed=self.cfg.get("signed", False) if signed is None else signed)

    def pos(self):
        return (self.value(self.cfg.get("x", "x")) / self.unit, self.value(self.cfg.get("z", "z")) / self.unit)

    def angle(self):
        return self.value(self.cfg.get("angle", "angle"), signed=False) % self.circle

    def watched(self):
        return tuple(self.value(w, signed=False) for w in self.cfg.get("watch", []))

    def diff_block(self):
        d = self.cfg.get("diff")
        return bytes(self.emu.peek(int(d["addr"], 16), int(d["size"]))) if d else b""

    # ---- acting
    def run(self, toks, record=True):
        toks = split(toks) if isinstance(toks, str) else list(toks)
        self._play(toks)
        if record:
            self.out.extend(toks)

    def err(self, target):
        """Signed shortest heading difference target - now, in RAM units."""
        h = self.circle // 2
        return (target - self.angle() + h) % self.circle - h

    def measure(self):
        for _ in range(4):
            a0 = self.angle()
            self.run([self.cfg.get("right", "right") + ":8", "w4"])
            d = (self.angle() - a0 + self.circle // 2) % self.circle - self.circle // 2
            if d:
                self.rate = d / 8.0
                return
            self.run(["w10"])
        raise SystemExit("walk: the heading did not change on %r: check game.json \"walk\" \"angle\" and \"right\""
                         % self.cfg.get("right", "right"))

    def turn(self, target, tol=None):
        """Turn on the spot to `target` with real presses, reading the heading back each time."""
        if self.rate is None:
            self.measure()
        # One frame of turning is the finest step there is: a tighter tolerance would oscillate.
        tol = max(tol if tol is not None else self.circle // 200, int(math.ceil(abs(self.rate))), 1)
        for _ in range(24):
            e = self.err(target)
            if abs(e) <= tol:
                return True
            n = max(1, min(60, int(round(abs(e) / abs(self.rate)))))
            key = self.cfg.get("right", "right") if (e > 0) == (self.rate > 0) else self.cfg.get("left", "left")
            a0 = self.angle()
            self.run(["%s:%d" % (key, n), "w4"])
            if self.angle() == a0:
                self.run(["w10"])
        return abs(self.err(target)) <= tol

    def heading_to(self, x, z):
        """Heading towards (x, z): 0 = +z, a quarter circle = +x (the measured turn direction does not matter)."""
        px, pz = self.pos()
        return int(round(math.atan2(x - px, z - pz) / (2 * math.pi) * self.circle)) % self.circle

    def go(self, x, z):
        near = float(self.cfg.get("near", 0.15))
        if self.mode == "grid":
            return self.go_grid(int(x), int(z))
        if self.mode == "stick":
            return self.go_stick(x, z)
        best, stall, boost = 1e18, 0, 1
        run, walk = self.cfg.get("run", "square+up"), self.cfg.get("walk", "up")
        for _ in range(160):
            px, pz = self.pos()
            d = math.hypot(x - px, z - pz)
            if d < near:
                return True
            if d > best - near / 15:
                stall += 1
                if stall >= 3:
                    return False
            else:
                stall = 0
            best = min(best, d)
            self.turn(self.heading_to(x, z), max(1, self.circle // 50))
            if d > 10 * near:
                key, n = run, 12
            elif d > 3 * near:
                key, n = run, 6
            else:
                key, n = walk, max(6, min(30, int(d / near * 6)))
            p0 = self.pos()
            self.run(["%s:%d" % (key, n * boost), "w6"])
            # A press the game swallows (Silent Hill ignores the first ~12 frames of a run after a turn): press
            # longer next time; only a press of 8x length that still does not move counts as a wall.
            if self.pos() == p0 and boost < 8:
                boost *= 2
                stall = max(0, stall - 1)
            elif self.pos() != p0:
                boost = 1
        return False

    # ---- stick mode
    def stick(self, ang, mag, n):
        """(token, the angle really pushed) for the stick at `ang` (radians: 0 = up, a quarter turn = right) and
        tilt `mag`, held n frames. Tilts come in steps, so the pushed angle differs a little from the asked one."""
        step, top = int(self.cfg.get("tilt_step", 10)), int(self.cfg.get("tilt_max", 80))
        comp, parts = [], []
        for v, pos, neg in ((math.cos(ang) * mag, "up", "down"), (math.sin(ang) * mag, "right", "left")):
            m = min(top, int(round(abs(v) / step)) * step)
            comp.append(m if v > 0 else -m)
            if m:
                parts.append((pos if v > 0 else neg) + ("" if m == top else str(m)))
        if not parts:
            parts, comp = ["up%d" % step], [step, 0]
        return "%s:%d" % ("+".join(parts), n), math.atan2(comp[1], comp[0])

    def push(self, ang, mag, n):
        """Push the stick for n frames (at least 12); (distance moved, world heading at the end or None, the
        angle pushed, steady). The heading is read over the last four frames, and over the four before them:
        "steady" says the two agree. Characters start late and turn gradually, and the camera swings behind
        them, so only a steady heading tells how the stick maps to the world right now."""
        n = max(12, n)
        p0 = self.pos()
        self.run([self.stick(ang, mag, n - 8)[0]])
        tok, real = self.stick(ang, mag, 4)
        p1 = self.pos()
        self.run([tok])
        p2 = self.pos()
        self.run([tok])
        p3 = self.pos()
        head = lambda a, b: math.atan2(b[0] - a[0], b[1] - a[1])          # noqa: E731
        d1, d2 = math.hypot(p2[0] - p1[0], p2[1] - p1[1]), math.hypot(p3[0] - p2[0], p3[1] - p2[1])
        moving = d1 > 1e-6 and d2 > 1e-6 and min(d1, d2) > max(d1, d2) / 4
        steady = moving and abs((head(p2, p3) - head(p1, p2) + math.pi) % (2 * math.pi) - math.pi) < 0.12
        return math.hypot(p3[0] - p0[0], p3[1] - p0[1]), (head(p2, p3) if d2 > 1e-6 else None), real, steady

    def steady(self, ang, mag, n):
        """Push in one direction until the heading is steady (up to five pushes); (heading or None, angle pushed)."""
        w = real = None
        for _ in range(5):
            _, w, real, ok = self.push(ang, mag, n)
            if ok:
                break
        return w, real

    def go_stick(self, x, z):
        near, hold = float(self.cfg.get("near", 0.15)), int(self.cfg.get("hold", 12))
        top = int(self.cfg.get("tilt_max", 80))
        slow, rest = int(self.cfg.get("slow", top // 2)), self.cfg.get("rest", "w8")
        wrap = lambda a: (a + math.pi) % (2 * math.pi) - math.pi          # noqa: E731
        if self.sign is None:                    # is the world mirrored against the stick? up, then right
            w1, _ = self.steady(0.0, top, hold)
            w2, _ = self.steady(math.pi / 2, top, hold)
            if w1 is None or w2 is None:
                return False
            self.sign = 1 if wrap(w2 - w1) > 0 else -1
            self.rot = wrap(w2 - self.sign * math.pi / 2)
            print('walk: stick and world are %s ("flip": %s in game.json "walk" skips this probe)'
                  % (("mirrored", "true") if self.sign < 0 else ("the same way round", "false")))
        best, blocked, idle, unsteady, deaf, went = 1e18, 0, 0, 0, 0, False
        for _ in range(240):
            px, pz = self.pos()
            d = math.hypot(x - px, z - pz)
            if d < near:
                return True
            idle = 0 if d < best - near / 15 else idle + 1
            best = min(best, d)
            if blocked >= 3 or idle >= 12:       # a wall (no movement), or sliding along one (no progress)
                if not went:
                    print("walk: the stick moves nothing here (in cover at a wall, a menu or a scene open?): "
                          "free him first, e.g. `t a,w30`")
                return False
            far = d > 5 * near
            if not far:
                self.run([rest])                 # close: every push starts from standing still, so it is short
            ang = 0.0 if self.rot is None else self.sign * wrap(math.atan2(x - px, z - pz) - self.rot)
            moved, w, real, ok = self.push(ang, top if far else slow, hold)
            blocked = blocked + 1 if moved < near / 50 else 0
            went = went or moved >= near / 50
            unsteady = 0 if ok else unsteady + 1
            if w is not None and (ok or self.rot is None or unsteady >= 3):
                new = wrap(w - self.sign * real)             # (a camera that never rests: take what there is)
                # The camera cannot swing far during one push. A heading far from where the stick pointed
                # means something else decides where he goes: a wall he slides along, or the game moving him
                # (a scripted scene). Keep the old mapping; after three such pushes in a row give up.
                if self.rot is not None and abs(wrap(new - self.rot)) > 1.05:
                    deaf += 1
                    if deaf >= 3:
                        print("walk: he does not go where the stick points (sliding along a wall, or a scripted "
                              "scene): plan around it with more go items")
                        return False
                else:
                    deaf, self.rot = 0, new
        return False

    def go_grid(self, x, z):
        moves = self.cfg.get("moves") or {"up": [0, -1], "down": [0, 1], "left": [-1, 0], "right": [1, 0]}
        after = split(self.cfg.get("after", "w20"))
        for _ in range(400):
            px, pz = map(int, self.pos())
            if (px, pz) == (x, z):
                return True
            dx, dz = (x > px) - (x < px), (z > pz) - (z < pz)
            want = [dx, 0] if dx else [0, dz]
            keys = [k for k, m in moves.items() if list(m) == want]
            if not keys:
                return False
            self.run([keys[0]] + after)
            if tuple(map(int, self.pos())) == (px, pz):
                return False                            # a wall: plan around it with more go items
        return False

    # ---- survey
    def snap(self):
        p = os.path.join(self.tmp, "s.state")
        self.emu.save_state(p)
        return zlib.compress(open(p, "rb").read(), 1)

    def load(self, blob):
        p = os.path.join(self.tmp, "s.state")
        open(p, "wb").write(zlib.decompress(blob))
        self.emu.load_state(p)

    def moves(self, poke):
        """(label, tokens) of every move tried from a cell."""
        if self.mode == "grid":
            after = self.cfg.get("after", "w20")
            return [(k, "%s,%s" % (k, after)) for k in (self.cfg.get("moves") or
                    {"up": 0, "down": 0, "left": 0, "right": 0})]
        steps = int(self.cfg.get("steps", 48))
        if self.mode == "stick":
            return [(h, "%s,w10" % self.stick(h * math.pi / 4, int(self.cfg.get("tilt_max", 80)), steps)[0])
                    for h in range(8)]
        out = []
        for h in range(8):
            a = h * self.circle // 8
            out.append((a, ("%s:%d,w10" % (self.cfg.get("run", "square+up"), steps), a)))
        return out

    def survey(self, maxcells=200, cell=None, act=False, poke=False):
        self.tmp = tempfile.mkdtemp(prefix="walk")
        unitcell = float(cell if cell is not None else self.cfg.get("cell", 1 if self.mode == "grid" else 2))
        key = lambda p: (int(math.floor(p[0] / unitcell)), int(math.floor(p[1] / unitcell)))
        if self.mode == "tank" and self.rate is None and not poke:
            self.measure()
            self.out = []
        start = key(self.pos())
        flags0 = self.watched()
        cells = {start: ("", self.pos())}
        marks, found = {}, []
        queue = [(start, self.snap(), "")]
        while queue and len(cells) < maxcells:
            k, st, route = queue.pop(0)
            for label, mv in self.moves(poke):
                self.load(st)
                self.out = []
                if self.mode == "tank":
                    toks, a = mv
                    if poke:
                        b = a.to_bytes(2, "little")
                        for addr in self.cfg.get("face_poke") or []:
                            self.out.append("poke:%s=%s" % (addr, b.hex()))
                            self.emu.poke(int(addr, 16), b)
                        self.run(["w2"])
                    else:
                        self.turn(a, max(1, self.circle // 64))
                    self.run(toks)
                else:
                    self.run(mv)
                p1 = self.pos()
                self.run(["w20"])
                p2 = self.pos()
                here = self.snap()
                r = ",".join(([route] if route else []) + self.out)
                nk = key(p2)
                if math.hypot(p2[0] - p1[0], p2[1] - p1[1]) > unitcell / 2:
                    marks.setdefault(nk, "!")
                if self.watched() != flags0:
                    marks[nk] = "*"
                if act:
                    before = self.diff_block()
                    self.run(self.cfg.get("act", "cross,w60,cross,w60"))
                    after = self.diff_block()
                    if after != before:
                        d = self.cfg["diff"]
                        offs = [int(d["addr"], 16) + i for i in range(len(before)) if before[i] != after[i]]
                        found.append((nk, " ".join("%X" % o for o in offs[:8]), r + "," + self.cfg.get("act", "")))
                if nk not in cells:
                    cells[nk] = (r, p2)
                    queue.append((nk, here, r))
        return start, cells, marks, found, len(queue)


def ascii_map(start, cells, marks):
    xs = [k[0] for k in cells]
    zs = [k[1] for k in cells]
    lines = []
    for cz in range(max(zs), min(zs) - 1, -1):
        row = "".join("S" if (cx, cz) == start else marks.get((cx, cz), "#") if (cx, cz) in cells else "."
                      for cx in range(min(xs), max(xs) + 1))
        lines.append("%6d %s" % (cz, row))
    return lines


def main(argv=None):
    import emu as E
    argv = list(sys.argv[1:] if argv is None else argv)
    flags = {a for a in argv if a.startswith("--")}
    opt = lambda name, default=None: argv[argv.index(name) + 1] if name in argv else default
    args = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] not in
            ("--png", "--cells", "--cell", "--out"))]
    if len(args) < 3 or args[1] not in ("go", "map"):
        raise SystemExit(__doc__)
    game = E.Game(args[0])
    cfg = game.meta.get("walk")
    if not cfg:
        raise SystemExit('game.json has no "walk" block (see python3 tools/walk.py --help)')
    emu, rest, _ = E.start(game, args[2])
    E.play(emu, game, rest)
    w = Walker(emu, lambda toks: E.play(emu, game, E.expand(game, toks)), cfg, game.ram())
    if args[1] == "go":
        if len(args) < 4:
            raise SystemExit("walk.py SLUG go ROUTE \"PLAN\"")
        for item in [p.strip() for p in args[3].split(";") if p.strip()]:
            op, _, arg = item.partition(" ")
            if op == "go":
                x, z = map(float, arg.split())
                ok = w.go(x, z)
            elif op == "face":
                ok = w.turn(int(arg, 16))
            elif op == "t":
                w.run(arg)
                ok = True
            else:
                raise SystemExit("unknown plan item %r" % item)
            px, pz = w.pos()
            print("after %-28s x=%.2f z=%.2f%s%s watch=%s" % (
                item[:28], px, pz, " angle=%x" % w.angle() if w.mode == "tank" else "", "" if ok else " (stopped short)",
                " ".join("%x" % v for v in w.watched())))
        if opt("--png"):
            emu.screen_png(opt("--png"))
        print("ROUTE " + ",".join(w.out))
        return 0
    out = opt("--out", os.path.join("work", "walk", game.platform, game.slug))
    os.makedirs(out, exist_ok=True)
    if "--poke" in flags and not cfg.get("face_poke"):
        raise SystemExit('--poke needs game.json "walk" "face_poke" (the heading address(es))')
    start, cells, marks, found, left = w.survey(int(opt("--cells", 200)),
                                                float(opt("--cell")) if opt("--cell") else None,
                                                "--act" in flags, "--poke" in flags)
    print("%d cells reached, %d left in the queue (S start, # reached, * watch changed, ! scripted move)"
          % (len(cells), left))
    print("\n".join(ascii_map(start, cells, marks)))
    for k, offs, r in found:
        print("act changed %s at cell %d,%d (route in cells.txt)" % (offs, k[0], k[1]))
    with open(os.path.join(out, "cells.txt"), "w") as f:
        for k, (r, p) in sorted(cells.items()):
            f.write("%d,%d | x=%.3f z=%.3f%s | %s\n" % (k[0], k[1], p[0], p[1], " " + marks[k] if k in marks else "", r))
        for k, offs, r in found:
            f.write("act %d,%d | %s | %s\n" % (k[0], k[1], offs, r))
    print("routes: " + os.path.join(out, "cells.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
