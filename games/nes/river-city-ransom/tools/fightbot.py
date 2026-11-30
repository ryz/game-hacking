#!/usr/bin/env python3
"""Fight bot for River City Ransom: plays a route, then steers Alex at the enemies by RAM and prints the
tokens it pressed, so the fight becomes an ordinary reproducible route.

  python3 games/nes/river-city-ransom/tools/fightbot.py ROUTE [--steps N] [--until-flag] [--kick a|b]

ROUTE starts at a checkpoint (`@pw_max,WARP:08,w420`). Every step is one token (`up:6`, `right:8`, `b`, ...);
the bot stops when both enemy slots have stamina 0 for a while, when 0044/0045 changes (--until-flag) or
after N steps. Output: the token list (append it to ROUTE) and the RAM at the end.
RAM: P1 x 0083/sect 008C/depth 009E, enemies at +2/+3; stamina 04BF (P1), 04C1/04C2 (enemies).
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "tools"))
import emu as E  # noqa: E402


def pos(m, i):
    x = m.peek(0x83 + i, 1)[0] + 256 * m.peek(0x8C + i, 1)[0]
    return x, m.peek(0x9E + i, 1)[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("route")
    ap.add_argument("--steps", type=int, default=120)
    ap.add_argument("--until-flag", action="store_true")
    ap.add_argument("--kick", default="b")
    ap.add_argument("--shots", help="directory: a frame every --every steps and at flag changes, plus sheet.png")
    ap.add_argument("--every", type=int, default=12)
    ap.add_argument("--advance", choices=["left", "right"], help="walk this way while no enemy is near; stop at an area change")
    a = ap.parse_args()
    game = E.Game("river-city-ransom")
    m, rest, _ = E.start(game, a.route)
    E.play(m, game, rest)
    flags0 = m.peek(0x44, 2)
    out, dead = [], 0
    area0 = m.peek(0x42, 1)
    pngs, flags_seen = [], flags0
    for _ in range(a.steps):
        st = m.peek(0x4C1, 2)
        if a.until_flag and m.peek(0x44, 2) != flags0:
            break
        px, py = pos(m, 0)
        alive = [i for i in (2, 3) if st[i - 2] > 0]
        if a.advance:
            if m.peek(0x42, 1) != area0:
                break
            alive = [i for i in alive if abs(pos(m, i)[0] - px) < 140]
        if not alive and a.advance:
            tok = a.advance + ":30"
        elif not alive:
            dead += 1
            if dead > 6:
                break
            tok = "w20"
        else:
            dead = 0
            tx, ty = min((pos(m, i) for i in alive), key=lambda p: abs(p[0] - px) + abs(p[1] - py))
            dx, dy = tx - px, ty - py
            if abs(dy) > 5:
                tok = ("up" if dy > 0 else "down") + ":6"
            elif abs(dx) > 26:
                tok = ("right" if dx > 0 else "left") + ":8"
            else:
                tok = ("right" if dx > 0 else "left") + ":2," + a.kick
        for t in tok.split(","):
            E.step(m, game, t)
        out.append(tok)
        fl = m.peek(0x44, 2)
        if a.shots and (len(out) % a.every == 0 or fl != flags_seen):
            os.makedirs(a.shots, exist_ok=True)
            pth = os.path.join(a.shots, "s%03d_%s.png" % (len(out), fl.hex()))
            m.screen_png(pth)
            pngs.append(pth)
        flags_seen = fl
    print(",".join(out))
    if pngs:
        E.sheet(pngs, os.path.join(a.shots, "sheet.png"), cols=6,
                labels=[os.path.basename(x)[:-4] for x in pngs])
    print("# 04BF", m.peek(0x4BF, 4).hex(), "0044", m.peek(0x44, 2).hex(), "area", m.peek(0x42, 1).hex(),
          "money", m.peek(0x4C7, 3).hex(), file=sys.stderr)


if __name__ == "__main__":
    main()
