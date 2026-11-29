"""Room data of Resident Evil 3 (PS1): every CD_DATA/STAGEn/Rsrr.ARD (extracted with disc_extract.py) is an archive:
+0 (total size, entry count), then (size, type) per entry; entries start at 0x800, each padded to 0x800. The room
file (RDT) is the entry whose type has low 16 bits 0 (entry 9 in every room seen). RDT: 8-byte header, 23 offsets
(relative to the RDT); [16] = script (SCD).
Door record (opcode 0x61 door_aot_se, 32 bytes; 0x62 door_aot_set_4p, 40 bytes with 4 corner points instead of
x,z,w,h): +1 id, +2 type (1 door), +6 x, +8 z, +10 w, +12 h (trigger box), +14 next x, +16 next y, +18 next z,
+20 next facing (0-4095), +22 next stage (0 = stage 1), +23 next room, +24 next camera, +25 floor, +26 door
model, +27 door anim, +28 knock, +29 key item, +30 key type, +31 free.
usage: python3 rdt_scan.py DIR [doors|warps|rdt]   (DIR = .../x/CD_DATA)"""
import struct, glob, os, sys

def rdt_of(path):
    d = open(path, 'rb').read()
    n = struct.unpack('<I', d[4:8])[0]; off = 0x800; best = None
    for k in range(1, n + 1):
        sz, t = struct.unpack('<II', d[k * 8:k * 8 + 8])
        e = d[off:off + sz]
        if sz > 0x100 and (t & 0xffff) == 0 and 0 < struct.unpack('<I', e[8 + 64:8 + 68])[0] < sz:
            best = (off, e)
        off += (sz + 0x7ff) & ~0x7ff
    return best

def doors(e):
    o = struct.unpack('<23I', e[8:100]); out = []
    for i in range(o[16], len(e) - 40):
        if e[i] == 0x61 and e[i + 2] == 1:
            x, z, w, h = struct.unpack('<hhHH', e[i + 6:i + 14]); n = 32
        elif e[i] == 0x62 and e[i + 2] == 1:
            pts = struct.unpack('<8h', e[i + 6:i + 22]); x, z = pts[0], pts[1]; w = h = 1000; n = 40
        else: continue
        if not (0 < w < 30000 and 0 < h < 30000): continue
        b = e[i + n - 18:i + n]
        nx, ny, nz, nd = struct.unpack('<hhhH', b[0:8])
        if nd >= 4096 or b[8] > 7 or b[9] > 0x30: continue
        out.append((i, e[i:i + n], x, z, nx, ny, nz, nd, b[8], b[9], b[10], b[11], b[15]))
    return out

if __name__ == '__main__':
    root, what = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'doors')
    for p in sorted(glob.glob(os.path.join(root, 'STAGE[1-7]/R*.ARD'))):
        nm = os.path.basename(p)[1:4]; r = rdt_of(p)
        if r is None: print(nm, 'no RDT'); continue
        if what == 'rdt': print(nm, 'rdt at', hex(r[0]), 'size', len(r[1])); continue
        for (i, rec, x, z, nx, ny, nz, nd, st, rm, cam, fl, key) in doors(r[1]):
            print('%s +%05x op%02x (%d,%d) -> R%d%02x cam%d (%d,%d,%d) a%d key%02x  %s' % (
                nm, i, rec[0], x, z, st + 1, rm, cam, nx, ny, nz, nd, key, rec.hex()))
