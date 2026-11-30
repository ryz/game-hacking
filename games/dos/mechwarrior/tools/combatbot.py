#!/usr/bin/env python3
"""Combat bot for MechWarrior (DOS, EGA 320x200): plays a route into the cockpit with a target locked
(`enter` draws a green box around the enemy), then keeps the box centred by turning and fires all weapons
(`tab`) when it is centred and the heat bar is low. It reads only the picture, and prints the tokens it
pressed, so the fight becomes an ordinary reproducible route (append them to ROUTE).

  python3 games/dos/mechwarrior/tools/combatbot.py ROUTE [--steps N] [--shots DIR] [--every K]

Stops when the cockpit frame is gone (debriefing) or after N steps.
Screen facts (measured 2026-11-30): view y 18-100; lock box = green (0,170,0) rectangle;
turning about 0.37 degree per frame held; heat bar x 199-207, y 115-185, red fill.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "tools"))
import emu as E  # noqa: E402


def box_x(img):
    px = img.load()
    cols = []
    for x in range(12, 308):
        n = 0
        for y in range(46, 104):
            r, g, b = px[x, y]
            if g >= 150 and r < 60 and b < 60:
                n += 1
        if n >= 14 and not (157 <= x <= 163):
            cols.append(x)
    if not cols:
        return None
    return (min(cols) + max(cols)) / 2


def heat(img):
    px = img.load()
    n = 0
    for x in range(197, 208):
        for y in range(115, 186):
            r, g, b = px[x, y]
            if r > 150 and g < 100 and b < 100:
                n += 1
    return n


def in_cockpit(img):
    return img.size == (320, 200) and img.load()[3, 3] == (0, 0, 170)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("route")
    ap.add_argument("--steps", type=int, default=80)
    ap.add_argument("--shots")
    ap.add_argument("--every", type=int, default=5)
    ap.add_argument("--rate", type=float, default=0.7, help="frames of turning per pixel of offset")
    ap.add_argument("--heat", type=int, default=250, help="fire only below this many red heat pixels")
    a = ap.parse_args()
    game = E.Game("mechwarrior")
    m, rest, _ = E.start(game, a.route)
    E.play(m, game, rest)
    out, pngs, lost = [], [], 0
    for i in range(a.steps):
        img = m.image().convert("RGB")
        if not in_cockpit(img):
            print("# cockpit gone at step", i)
            break
        bx, h = box_x(img), heat(img)
        if bx is None:
            lost += 1
            tok = "enter,w10" if lost % 3 else "right:40,w10"
        else:
            lost = 0
            off = bx - 160
            if abs(off) > 5:
                k = max(3, min(70, int(abs(off) * a.rate)))
                tok = ("right:%d" if off > 0 else "left:%d") % k
            elif h < a.heat:
                tok = "tab,w20"
            else:
                tok = "w30"
        E.play(m, game, E.split(tok))
        out.append(tok)
        print("%3d box=%s heat=%d %s" % (i, None if bx is None else int(bx), h, tok), file=sys.stderr)
        if a.shots and i % a.every == 0:
            os.makedirs(a.shots, exist_ok=True)
            p = os.path.join(a.shots, "%03d.png" % i)
            m.image().save(p)
            pngs.append(p)
    if a.shots and pngs:
        E.sheet(pngs, os.path.join(a.shots, "sheet.png"), cols=6, labels=[os.path.basename(p) for p in pngs])
    print(",".join(out))


if __name__ == "__main__":
    main()
