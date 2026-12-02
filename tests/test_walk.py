"""tools/walk.py against simulated characters (no emulator): tank steering, grid steps, the survey."""
import math, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import walk  # noqa: E402

RAM = {"x": {"addr": "100", "size": 4}, "z": {"addr": "104", "size": 4}, "angle": {"addr": "108", "size": 2},
       "events": {"addr": "10C", "size": 1}, "items": {"addr": "110", "size": 4}}


class Sim:
    """A tank-control character: left raises the heading by `rate` per frame (the opposite of Silent Hill, so the
    walker must measure the direction), run = 0.02 units/frame, walk = 0.008; a wall at z = 3; an event flag
    and an item at (1, 2) taken with cross."""

    def __init__(self, rate=34, ignore_first=0):
        self.mem = bytearray(0x200)
        self.x = self.z = 0.0
        self.a = 0
        self.rate = rate
        self.ignore = ignore_first          # turn presses the game drops (a message still closing)
        self.sync()

    def sync(self):
        self.mem[0x100:0x104] = int(round(self.x * 4096)).to_bytes(4, "little", signed=True)
        self.mem[0x104:0x108] = int(round(self.z * 4096)).to_bytes(4, "little", signed=True)
        self.mem[0x108:0x10A] = (self.a % 4096).to_bytes(2, "little")
        if math.hypot(self.x - 1, self.z - 2) < 0.4:
            self.mem[0x10C] = 1

    def peek(self, addr, n):
        return bytes(self.mem[addr:addr + n])

    def poke(self, addr, data):
        self.mem[addr:addr + len(data)] = data
        self.a = int.from_bytes(self.mem[0x108:0x10A], "little")

    def save_state(self, path):
        open(path, "wb").write(repr((self.x, self.z, self.a, bytes(self.mem))).encode())

    def load_state(self, path):
        self.x, self.z, self.a, mem = eval(open(path).read())
        self.mem = bytearray(mem)

    def play(self, toks):
        for t in toks:
            if t.startswith("w") and t[1:].isdigit():
                continue
            if t.startswith("poke:"):
                continue                     # applied by the walker through poke()
            key, _, n = t.partition(":")
            n = int(n or 8)
            if key in ("left", "right"):
                if self.ignore:
                    self.ignore -= 1
                    continue
                self.a += (self.rate if key == "left" else -self.rate) * n
            elif key in ("square+up", "up"):
                v = 0.02 if key == "square+up" else 0.008
                h = self.a / 4096.0 * 2 * math.pi
                for _ in range(n):
                    nx, nz = self.x + v * math.sin(h), self.z + v * math.cos(h)
                    if nz < 3:
                        self.x, self.z = nx, nz
            elif key == "cross" and math.hypot(self.x - 1, self.z - 2) < 0.6:
                self.mem[0x110] = 0xA0
            self.sync()


CFG = {"mode": "tank", "signed": True, "unit": 4096, "circle": 4096, "near": 0.15, "watch": ["events"],
       "steps": 25, "cell": 0.5, "act": "cross,w60", "diff": {"addr": "110", "size": 4},
       "face_poke": ["108"]}


def test_tank_go_and_face_measure_the_turn_direction():
    s = Sim(ignore_first=1)
    w = walk.Walker(s, s.play, CFG, RAM)
    assert w.go(2.0, 1.5)
    x, z = w.pos()
    assert math.hypot(x - 2, z - 1.5) < 0.15
    assert w.rate == -34                             # right lowers the heading here (Silent Hill: raises): measured
    assert w.turn(0x800) and abs(w.err(0x800)) <= 20
    assert not any(t.startswith("poke") for t in w.out)     # honest: real presses only
    # the printed route replays to the same place on a fresh character
    s2 = Sim(ignore_first=1)
    s2.play(w.out)
    assert abs(s2.x - s.x) < 1e-9 and abs(s2.z - s.z) < 1e-9


def test_tank_go_stops_at_a_wall():
    s = Sim()
    w = walk.Walker(s, s.play, CFG, RAM)
    assert not w.go(0.0, 5.0)
    assert w.pos()[1] < 3


def test_survey_finds_area_events_and_pickups(tmp_path):
    s = Sim()
    w = walk.Walker(s, s.play, CFG, RAM)
    start, cells, marks, found, left = w.survey(maxcells=60, act=True, poke=True)
    assert len(cells) == 60 and start == (0, 0)
    assert all(k[1] <= 5 for k in cells)             # z < 3: the wall holds (cells of 0.5)
    assert "*" in marks.values()                      # the event at (1, 2)
    assert found and found[0][1] == "110"
    lines = walk.ascii_map(start, cells, marks)
    assert any("S" in l for l in lines) and any("*" in l for l in lines)
    # every cell's route leads there from the start
    k, (route, p) = next((k, v) for k, v in cells.items() if k != start)
    s2 = Sim()
    for t in walk.split(route):
        if t.startswith("poke:"):
            addr, val = t[5:].split("=")
            s2.poke(int(addr, 16), bytes.fromhex(val))
        else:
            s2.play([t])
    assert abs(s2.x - p[0]) < 1e-6 and abs(s2.z - p[1]) < 1e-6


class Grid(Sim):
    """A grid character: arrow keys step one square; a wall at x = 3."""

    def play(self, toks):
        for t in toks:
            step = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}.get(t)
            if step and self.x + step[0] < 3:
                self.x += step[0]
                self.z += step[1]
            self.mem[0x100:0x102] = int(self.x).to_bytes(2, "little", signed=True)
            self.mem[0x104:0x106] = int(self.z).to_bytes(2, "little", signed=True)


def test_grid_go_and_survey():
    ram = {"x": {"addr": "100", "size": 2}, "y": {"addr": "104", "size": 2}}
    cfg = {"mode": "grid", "x": "x", "z": "y", "signed": True}
    g = Grid()
    w = walk.Walker(g, g.play, cfg, ram)
    assert w.go(2, -3) and w.pos() == (2, -3)
    assert not w.go(5, -3)                            # the wall at x = 3
    start, cells, _, _, _ = w.survey(maxcells=30)
    assert len(cells) == 30 and all(k[0] < 3 for k in cells)
