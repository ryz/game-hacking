"""List the creature records (opcode 0x1B, 22 bytes) of every room file (extracted with rdt_extract.py).
Per record: type/state/id (+1, +2, +3) and three words (+8, +12, +16: facing, X, Z as far as checked).
Type byte (2026-11-29, by warping into the rooms): 00/01/11 zombies, 02 Cerberus, 03 giant spider, 05 crows,
06 Hunter (stage 3 caves: same byte, not seen), 07 wasps, 08 Plant 42, 09 Chimera, 0A adders, 0B small sharks,
0C Tyrant, 0D/12 Yawn, 0E Neptune (likely), 04/13 Black Tiger's den; 20-2E people (21 Jill, 22 Barry, 23 Rebecca,
24 Wesker, 25 Kenneth, 26 Richard, 28 Enrico; inferred). State 0x80 = hidden until an event.
Records inside a flag test of the init script only appear in the matching story state.
usage: python3 rdt_creatures.py DIR [jill|chris]"""
import struct, glob, os, sys
root = sys.argv[1]; p = '1' if (len(sys.argv) < 3 or sys.argv[2] == 'jill') else '0'
for f in sorted(glob.glob(os.path.join(root, 'STAGE[1-7]/ROOM*%s.RDT' % p))):
    d = open(f, 'rb').read(); nm = os.path.basename(f)[4:8]
    o = struct.unpack('<19I', d[0x48:0x48 + 76]); out = []
    for i in range(o[6], o[8] - 22):
        r = d[i:i + 22]
        if r[0] == 0x1B and r[4] == 1 and r[5] in (1, 2) and r[6:8] == b'\0\0':
            a, x, z = (struct.unpack('<h', r[k:k + 2])[0] for k in (8, 12, 16))
            out.append('%02x/%02x/%02x(%d,%d,%d)' % (r[1], r[2], r[3], a, x, z))
    if out: print('stage %d room %s' % (int(nm[0], 16) - 1, nm[1:3]), ' '.join(out))
