"""Final Fantasy (NES) world map helper.

  python3 games/nes/final-fantasy/tools/wmap.py X0 Y0 X1 Y1   print world tile ids (hex) of a rectangle
  python3 games/nes/final-fantasy/tools/wmap.py --entrances    every entrance: index, map id, tiles, WARP token

World map: 256 row pointers at file 0x4010, run-length rows (Data Crystal "World map data"); tile properties
2 bytes per tile at file 0x10 (second byte bit 7 = entrance, low bits its index); entrance -> map id table at
file 0x2C50 (bank 0 $AC40). The party stands at scroll + (7,7); WARP pokes the scroll ($27/$28).
"""
import os, sys
ROM = os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'rom', 'final-fantasy.nes')
d = open(ROM, 'rb').read()

def row(r):
    o = (d[0x4010 + 2 * r] | d[0x4011 + 2 * r] << 8) - 0x3FF0
    out = []
    while len(out) < 256:
        b = d[o]; o += 1
        if b == 0xFF: break
        if b < 0x80: out.append(b)
        else:
            c = d[o]; o += 1
            out += [b & 0x7F] * (256 if c == 0 else c)
    return out

W = [row(r) for r in range(256)]
PROP = {t: (d[0x10 + 2 * t], d[0x11 + 2 * t]) for t in range(128)}

if __name__ == '__main__':
    if sys.argv[1:2] == ['--entrances']:
        seen = {}
        for y in range(256):
            for x in range(256):
                b = PROP[W[y][x]][1]
                if b & 0x80: seen.setdefault(b & 0x7F, []).append((x, y))
        for e, tiles in sorted(seen.items()):
            x, y = tiles[0]
            tok = ''
            for dx, dy, key in ((0, 1, 'up'), (0, -1, 'down'), (1, 0, 'left'), (-1, 0, 'right')):
                a, b = PROP[W[y + dy][x + dx]]
                if not b & 0x80 and a in (0x06, 0x0D, 0x0E):
                    tok = 'WARP:%02X:%02X:%s' % (x + dx - 7, y + dy - 7, key); break
            print('%02x map %02x  %s  %s' % (e, d[0x2C50 + e], ' '.join('%02x,%02x' % t for t in tiles[:4]), tok))
    else:
        x0, y0, x1, y1 = [int(a, 16) for a in sys.argv[1:5]]
        print('   ' + ' '.join('%02x' % x for x in range(x0, x1 + 1)))
        for y in range(y0, y1 + 1):
            print('%02x ' % y + ' '.join('%02x' % W[y][x] for x in range(x0, x1 + 1)))
