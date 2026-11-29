"""Scan the room files (PSXUSA/STAGEn/ROOMsrrp.RDT, extracted with rdt_extract.py) for door records (opcode 0x0C,
26 bytes), item pick-ups (0x18, 26 bytes: +10 item id, +11 count) and print WARP arguments.
Door record: +1 id, +2 x, +4 z, +6 w, +8 h (trigger box), +10..13 door type, +14 lock flags, +15 room
(high 3 bits = stage+1, 0 = same stage), +16 x, +18 y, +20 z, +22 facing (0-4095) on arrival, +24 key item, +25 0x81.
The room file is loaded at 0x80122C00, so a record at file offset o is at RAM 0x80122C00+o; the dining room's hall
door (Jill and Chris) is at 0x8014AC24, and WARP overwrites its bytes +10..+25.
usage: python3 rdt_scan.py DIR [doors|items|warps]"""
import struct, glob, os, sys
root, what = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'warps')
seen = set()
for p in sorted(glob.glob(os.path.join(root, 'STAGE[1-7]/ROOM*1.RDT'))):
    d = open(p, 'rb').read(); nm = os.path.basename(p)[4:8]; src = int(nm[0], 16) - 1
    offs = struct.unpack('<19I', d[0x48:0x48 + 76])
    for i in range(offs[6], offs[8] - 26):
        x, z, w, h = struct.unpack('<hhHH', d[i + 2:i + 10])
        if what == 'items' and d[i] == 0x18 and 0 < d[i + 10] < 0x50 and d[i + 13] == 0xff and 0 < w < 8000 and 0 < h < 8000:
            print(nm, hex(i), 'item %02x x%d at (%d,%d)' % (d[i + 10], d[i + 11], x, z))
        if d[i] == 0x0C and d[i + 1] < 0x20 and 200 < w < 12000 and 200 < h < 12000 and d[i + 25] in (0x81, 0x01):
            R = d[i + 15]; st = (R >> 5) - 1 if R >> 5 else src; room = R & 0x1f
            nx, ny, nz, nd = struct.unpack('<hhhH', d[i + 16:i + 24])
            if not (0 <= nd < 4096) or abs(ny) > 20000 or st > 6: continue
            if what == 'doors':
                print(nm, hex(i), 'door %02x at (%d,%d) -> stage %d room %02x (%d,%d,%d) key %02x' % (d[i + 1], x, z, st, room, nx, ny, nz, d[i + 24]))
            elif (st, room) not in seen:
                seen.add((st, room)); Rn = ((st + 1) << 5) | room if st else room
                print('w%d%02x' % (st, room), (d[i + 10:i + 14] + bytes([0, Rn]) + d[i + 16:i + 24] + bytes([0, 0x81])).hex())
