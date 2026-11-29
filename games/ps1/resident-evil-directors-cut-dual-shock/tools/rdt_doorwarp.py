"""Every door record (opcode 0x0C) of all room files, Chris's and Jill's, that leads to the given rooms, as a
WARP argument (lock and key bytes cleared). Rooms that tools/warps.txt lacks (Yawn's attic 1:10, crow corridor
1:12, Black Tiger's den 2:0c, ...) are reached this way.
usage: python3 rdt_doorwarp.py DIR STAGE:ROOM [STAGE:ROOM ...]   (hex, RAM numbering: stage 0 = mansion 1F)"""
import struct, glob, os, sys
root = sys.argv[1]; want = [tuple(int(x, 16) for x in a.split(':')) for a in sys.argv[2:]]
for p in sorted(glob.glob(os.path.join(root, 'STAGE[1-7]/ROOM*.RDT'))):
    d = open(p, 'rb').read(); nm = os.path.basename(p)[4:8]; src = int(nm[0], 16) - 1
    offs = struct.unpack('<19I', d[0x48:0x48 + 76])
    for i in range(offs[6], offs[8] - 26):
        x, z, w, h = struct.unpack('<hhHH', d[i + 2:i + 10])
        if d[i] == 0x0C and d[i + 1] < 0x20 and 200 < w < 12000 and 200 < h < 12000 and d[i + 25] in (0x81, 0x01):
            R = d[i + 15]; st = (R >> 5) - 1 if R >> 5 else src; room = R & 0x1f
            nx, ny, nz, nd = struct.unpack('<hhhH', d[i + 16:i + 24])
            if not (0 <= nd < 4096) or abs(ny) > 20000 or st > 6 or (st, room) not in want: continue
            Rn = ((st + 1) << 5) | room if st else room
            print('%d:%02x from %s arrive (%d,%d) a%d key %02x  %s' % (st, room, nm, nx, nz, nd, d[i + 24],
                  (d[i + 10:i + 14] + bytes([0, Rn]) + d[i + 16:i + 24] + bytes([0, 0x81])).hex()))
