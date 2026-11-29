"""One WARP argument per room: the arrival half (bytes 14-31: x, y, z, facing, stage, room, camera, floor, door
model, door anim, knock, key, key type, free) of a door record (opcode 0x61/0x62) in another room file that leads
there, with the key cleared. `WARP:<36 hex>` (game.json) writes it behind a trigger box around Jill at `@start`
(R10D's dummy door record, RAM 8011CFAA, room files load at 8011A708) and presses cross.
usage: python3 rdt_doorwarp.py DIR [ROOM ...]   (DIR = .../x/CD_DATA; ROOM like 10a, 2 hex digits after the stage)
Without ROOM: every room reachable this way, first record found (sorted by source room)."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rdt_scan import rdt_of, doors
root = sys.argv[1]; want = set(a.lower() for a in sys.argv[2:])
files = {os.path.basename(p)[1:4].lower(): p for p in glob.glob(os.path.join(root, 'STAGE[1-7]/R*.ARD'))}
seen = {}
for src in sorted(files):
    for (i, rec, x, z, nx, ny, nz, nd, st, rm, cam, fl, key) in doors(rdt_of(files[src])[1]):
        tgt = '%d%02x' % (st + 1, rm)
        if tgt not in files or tgt == src or (nx, ny, nz) == (257, 257, 257) or abs(ny) > 15000: continue
        if want and tgt not in want: continue
        n = len(rec); arr = bytearray(rec[n - 18:n]); arr[15] = 0; arr[16] = 0
        seen.setdefault(tgt, []).append((src, cam, nx, ny, nz, nd, arr.hex()))
for tgt in sorted(seen):
    for k, (src, cam, nx, ny, nz, nd, h) in enumerate(seen[tgt]):
        if k and not want: break
        print('w%s | from R%s cam%d (%d,%d,%d) a%d | %s' % (tgt, src, cam, nx, ny, nz, nd, h))
