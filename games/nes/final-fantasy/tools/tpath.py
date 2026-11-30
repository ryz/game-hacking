"""Final Fantasy (NES): shortest walk inside a town, castle or dungeon map, as route tokens.

  python3 tools/play.py peek 7000 0x1000 --name final-fantasy > work/plan/final-fantasy/MAP.txt
  python3 games/nes/final-fantasy/tools/tpath.py work/plan/final-fantasy/MAP.txt TILESET X0 Y0 X1 Y1 [--show]

The current standard map (64x64 tile ids) is decompressed to $7000-$7FFF. Party tile = scroll ($29/$2A) + 7.
Tile properties: bank 0 $8800 + tileset*$100 (file 0x810 + ...), 2 bytes per tile; first byte bit 0 = blocked, 0x40 = exit (only entered as the goal).
TILESET: 0 town (Corneria checked); other maps: read the property table for theirs. The goal may be a blocked
tile with a shop/door/stairs property (the last step enters it). People (NPCs) are not in the map: they can block.
Output: tokens `up:16*3,left:16*2` (one tile = 16 frames held).
"""
import os, sys
from collections import deque

ROM = os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'rom', 'final-fantasy.nes')


def load(path):
    b = []
    for l in open(path):
        p = l.split()
        if len(p) > 1 and len(p[0]) == 4:
            try:
                b += [int(x, 16) for x in p[1:]]
            except ValueError:
                pass
    return b[:4096]


def walk(path, ts, x0, y0, x1, y1):
    m = load(path)
    d = open(ROM, 'rb').read()
    base = 0x810 + ts * 0x100

    def free(x, y):
        return (d[base + 2 * m[(y & 63) * 64 + (x & 63)]] & 0x41) == 0   # 0x40 = exit to the world map

    prev = {(x0, y0): None}
    q = deque([(x0, y0)])
    while q:
        c = q.popleft()
        if c == (x1, y1):
            break
        for dx, dy, k in ((0, -1, 'up'), (0, 1, 'down'), (-1, 0, 'left'), (1, 0, 'right')):
            n = ((c[0] + dx) & 63, (c[1] + dy) & 63)
            if n in prev:
                continue
            if n != (x1, y1) and not free(*n):
                continue
            prev[n] = (c, k)
            q.append(n)
    if (x1, y1) not in prev:
        return None
    keys = []
    c = (x1, y1)
    while prev[c]:
        c, k = prev[c]
        keys.append(k)
    keys.reverse()
    out = []
    for k in keys:
        if out and out[-1][0] == k:
            out[-1][1] += 1
        else:
            out.append([k, 1])
    return ','.join('%s:16' % k if n == 1 else '%s:16*%d' % (k, n) for k, n in out)


if __name__ == '__main__':
    a = sys.argv[1:]
    print(walk(a[0], int(a[1]), *[int(v, 16) for v in a[2:6]]))
