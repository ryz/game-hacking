"""Depth-first walker for Amberstar's maps: python3 games/dos/amberstar/tools/walk.py ROUTE [MAXSTEPS] [--3d]

2D maps: arrow keys. --3d (towns, dungeons): keypad 8/2/4/6 (forward, back, strafe), directions from the
facing byte 21938 (0 north, 1 east, 2 south, 3 west); exits are recorded and the walk goes on from a state
saved before the step.

Starts at ROUTE (e.g. @start), tries the four arrow keys from every reachable square, steps back after each
success, and prints the squares reached; it stops at the first move that changes the map (an exit) and
prints the map word and position after it. No savestates inside the walk: a load here loses keys. Position: x 21934, y 21936, map 21938 (words, game.json "ram")."""
import os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "tools"))
import emu as E

DIRS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
BACK = {"up": "down", "down": "up", "left": "right", "right": "left"}


def pos(m):
    b = m.peek(0x21934, 6)
    return b[0] | b[1] << 8, b[2] | b[3] << 8, b[4] | b[5] << 8


def main():
    route = sys.argv[1]
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    three_d = "--3d" in sys.argv
    limit = int(args[1]) if len(args) > 1 else 3000
    game = E.Game("dos/amberstar")
    m, rest, _ = E.start(game, route)
    E.play(m, game, rest + ["w20"])
    home = pos(m)
    if three_d:
        fwd = [(0, -1), (1, 0), (0, 1), (-1, 0)][home[2] & 3]
        right = (-fwd[1], fwd[0])
        DIRS.clear(); BACK.clear()
        DIRS.update({"kp8": fwd, "kp2": (-fwd[0], -fwd[1]), "kp6": right, "kp4": (-right[0], -right[1])})
        BACK.update({"kp8": "kp2", "kp2": "kp8", "kp6": "kp4", "kp4": "kp6"})
    st = os.path.join(tempfile.mkdtemp(), "s.state")
    BOX = (205, 145, 310, 195)                  # the movement panel: any other picture there is a popup
    panel = m.image().convert("RGB").crop(BOX).tobytes()
    popups = []
    loaded = [False]

    def popup(p, d):
        """A door lock, a sign, a person: close it (EXIT is keypad 9) and record it."""
        if m.image().convert("RGB").crop(BOX).tobytes() == panel:
            return False
        m.image().save("work/scout/amberstar/popup_%d_%d_%s.png" % (p[0], p[1], d))
        popups.append((p, d))
        for k in (["kp9", "w60"], ["esc", "w60"], ["kp9", "w60"], ["enter", "w60"]):
            if m.image().convert("RGB").crop(BOX).tobytes() == panel:
                break
            E.play(m, game, k)
        return True
    seen, walls, exits = {home[:2]}, set(), []
    steps = [0]

    def move(d, sure=False):
        """One step; a key that only closed an event message is repeated. sure: the step must succeed
        (stepping back), so other keys are tried to close a message first."""
        before = pos(m)
        E.play(m, game, [d, "w10"])
        steps[0] += 1
        if three_d:
            E.play(m, game, ["w20"])
            if pos(m)[:2] == before[:2] and m.image().convert("RGB").crop(BOX).tobytes() == panel and loaded[0]:
                E.play(m, game, [d, "w30"])         # the first key after a state load can be lost
            loaded[0] = False
            return
        tries = (["w30"], ["enter", "w60"], ["esc", "w60"], ["space", "w60"]) if sure else (["w30"],)
        for extra in tries:
            if pos(m)[:2] != before[:2]:
                break
            E.play(m, game, extra + [d, "w30"])
            steps[0] += 1

    def dfs(p):
        for d, (dx, dy) in DIRS.items():
            q = (p[0] + dx, p[1] + dy)
            if q in seen or (p, d) in walls or steps[0] > limit:
                continue
            if three_d:
                m.save_state(st)
            move(d)
            if three_d and popup(p, d):
                walls.add((p, d))
                if pos(m)[:2] != p:
                    goto(p)
                continue
            now = pos(m)
            if abs(now[0] - p[0]) + abs(now[1] - p[1]) > 1 or (three_d and now[2] != home[2]):
                exits.append((p, d, now))
                print("exit from %s %s -> x %d y %d word %04x" % (p, d, now[0], now[1], now[2]))
                m.image().save("work/scout/amberstar/exit_%d_%d_%s.png" % (p[0], p[1], d))
                if not three_d:
                    report()
                    raise SystemExit("walk stops at the exit")
                m.load_state(st)
                E.play(m, game, ["w20"])
                loaded[0] = True
                continue
            if now[:2] == p:
                walls.add((p, d))
                continue
            seen.add(now[:2])
            dfs(now[:2])
            move(BACK[d], True)
            if pos(m)[:2] != p:
                goto(p)
            if pos(m)[:2] != p:
                m.image().save("work/scout/amberstar/walk_stop.png")
                report()
                raise SystemExit("one-way step at %s %s, now %s (work/scout/amberstar/walk_stop.png)"
                                 % (p, d, pos(m)))
    def goto(target):
        """Walk back to TARGET over squares already seen (breadth-first path)."""
        from collections import deque
        for _ in range(3):
            start = pos(m)[:2]
            if start == target:
                return
            prev, todo = {start: None}, deque([start])
            while todo:
                c = todo.popleft()
                for d, (dx, dy) in DIRS.items():
                    n = (c[0] + dx, c[1] + dy)
                    if n in seen and n not in prev and (c, d) not in walls:
                        prev[n] = (c, d)
                        todo.append(n)
            if target not in prev:
                return
            path, c = [], target
            while prev[c]:
                c, d = prev[c]
                path.append(d)
            for d in reversed(path):
                move(d, True)

    def report():
        xs = [s[0] for s in seen]; ys = [s[1] for s in seen]
        print("map %04x start %s  squares %d  steps %d" % (home[2], home[:2], len(seen), steps[0]))
        for y in range(min(ys) - 1, max(ys) + 2):
            print("%3d " % y + "".join("@" if (x, y) == home[:2] else "." if (x, y) in seen else " "
                                       for x in range(min(xs) - 1, max(xs) + 2)))
        print("x from", min(xs) - 1)
    dfs(home[:2])
    report()
    for p, d, now in exits:
        print("exit from %s %s -> %s" % (p, d, now))
    for p, d in popups:
        print("popup from %s %s (work/scout/amberstar/popup_%d_%d_%s.png)" % (p, d, p[0], p[1], d))
    return
    xs = [s[0] for s in seen]; ys = [s[1] for s in seen]
    print("map %04x start %s  squares %d  steps %d" % (home[2], home[:2], len(seen), steps[0]))
    for y in range(min(ys) - 1, max(ys) + 2):
        print("%3d " % y + "".join("@" if (x, y) == home[:2] else "." if (x, y) in seen else " "
                                   for x in range(min(xs) - 1, max(xs) + 2)))
    print("x from", min(xs) - 1)
    for p, d, now in exits:
        print("exit from %s %s -> map %04x at %d,%d" % (p, d, now[2], now[0], now[1]))


if __name__ == "__main__":
    main()
