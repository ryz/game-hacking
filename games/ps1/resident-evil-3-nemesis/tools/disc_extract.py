"""List or extract the ISO 9660 files of the disc image (bin from `chdman extractcd`, MODE2/2352).
usage: disc_extract.py [list]            -> path, LBA, size of every file
       disc_extract.py x OUTDIR KEY ...  -> extract files whose path contains a KEY
BIN: env RE3_BIN, default work/disc/re3/re3.bin (copied from RE1's rdt_extract.py)."""
import sys, struct, os
BIN = os.environ.get('RE3_BIN', '/home/user/game-hacking/work/disc/re3/re3.bin')
f = open(BIN, 'rb')
def sec(n):
    f.seek(n*2352+24); return f.read(2048)
def read(lba, size):
    out = b''
    n = 0
    while len(out) < size:
        out += sec(lba+n); n += 1
    return out[:size]
pvd = sec(16)
root = pvd[156:190]
def walk(lba, size, path, res):
    data = read(lba, size)
    i = 0
    while i < len(data):
        l = data[i]
        if l == 0:
            i = (i//2048+1)*2048; continue
        rec = data[i:i+l]
        elba = struct.unpack('<I', rec[2:6])[0]; esz = struct.unpack('<I', rec[10:14])[0]
        flags = rec[25]; nl = rec[32]; name = rec[33:33+nl]
        if name not in (b'\x00', b'\x01'):
            nm = name.decode().split(';')[0]
            p = path + '/' + nm
            if flags & 2: walk(elba, esz, p, res)
            else: res.append((p, elba, esz))
        i += l
    return res
files = walk(struct.unpack('<I', root[2:6])[0], struct.unpack('<I', root[10:14])[0], '', [])
if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'x':
        out = sys.argv[2]
        for p, l, s in files:
            if any(k in p for k in sys.argv[3:]):
                d = os.path.join(out, p.lstrip('/')); os.makedirs(os.path.dirname(d), exist_ok=True)
                open(d, 'wb').write(read(l, s))
    else:
        for p, l, s in files: print(p, l, s)
