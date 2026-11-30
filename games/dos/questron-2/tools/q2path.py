#!/usr/bin/env python3
"""Questron II: shortest walk on a map file, printed as route tokens.

Usage: q2path.py MAPFILE X0 Y0 X1 Y1 [--width 30] [--pass HEX,HEX] [--wait 30] [--show]
MAPFILE is the game's tN.map (from rom/questron-2.zip, questrn2/), header 12 bytes, one byte per square,
rows of WIDTH squares (towns 30, the continents t0/t1 90). Passable bytes default to grass and bushes; --pass adds more.
The goal square itself may be impassable (a counter, a person): the walk stops next to it then.
"""
import sys, argparse
from collections import deque

WORLD = set(range(0x9c, 0x9f)) | set(range(0x88, 0x98))  # overworld t0/t1 (width 90): grass, forest
PASS = {0x7b, 0x7c, 0x7d, 0xa4, 0xa5, 0xa6, 0xa7, 0xa8, 0xa9, 0x58, 0x5a}  # grass, grass shaded by trees/walls (a4-a9), floors 58/5a; 31/32 trees, 41/42 bushes, walls, counters block

def load(path, width, off=12):
    d = open(path, 'rb').read()[off:]
    h = len(d) // width
    return [list(d[y*width:(y+1)*width]) for y in range(h)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('map'); ap.add_argument('coords', type=int, nargs=4)
    ap.add_argument('--width', type=int, default=30)
    ap.add_argument('--pass', dest='p', default='')
    ap.add_argument('--wait', type=int, default=30)
    ap.add_argument('--show', action='store_true')
    a = ap.parse_args()
    g = load(a.map, a.width)
    ok = set(WORLD if a.width == 90 else PASS) | {int(x, 16) for x in a.p.split(',') if x}
    x0, y0, x1, y1 = a.coords
    H, W = len(g), a.width
    prev = {(x0, y0): None}; q = deque([(x0, y0)])
    D = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}
    end = None
    while q:
        p = q.popleft()
        if p == (x1, y1): end = p; break
        for k, (dx, dy) in D.items():
            n = (p[0]+dx, p[1]+dy)
            if not (0 <= n[0] < W and 0 <= n[1] < H) or n in prev: continue
            if g[n[1]][n[0]] not in ok and n != (x1, y1): continue
            prev[n] = (p, k); q.append(n)
    if not end:
        sys.exit('no path')
    keys = []; p = end
    while prev[p]: p, k = prev[p][0], prev[p][1]; keys.append(k)
    keys.reverse()
    print(','.join('%s,w%d' % (k, a.wait) for k in keys))
    if a.show:
        for y in range(H):
            print(''.join('@' if (x, y) in ((x0, y0), (x1, y1)) else ('.' if g[y][x] in ok else '#') for x in range(W)))

if __name__ == '__main__':
    main()
