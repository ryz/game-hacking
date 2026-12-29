"""Etrian Odyssey cartridge file system: list and read files, LZ-compressed ones (.cmp) unpacked.
  python3 games/nds/etrian-odyssey/tools/rom.py ls [TEXT]     python3 .../rom.py get PATH [OUT]"""
import os
import struct
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))


def unlz(d):
    """Nintendo LZ77 (type 10)."""
    if d[0] != 0x10:
        raise ValueError("not LZ10: %s" % d[:4].hex())
    size, p, out = int.from_bytes(d[1:4], "little"), 4, bytearray()
    while len(out) < size:
        flags = d[p]
        p += 1
        for bit in range(8):
            if len(out) >= size:
                break
            if flags << bit & 0x80:
                n, back = (d[p] >> 4) + 3, ((d[p] & 15) << 8 | d[p + 1]) + 1
                p += 2
                for _ in range(n):
                    out.append(out[-back])
            else:
                out.append(d[p])
                p += 1
    return bytes(out[:size])


class Rom:
    def __init__(self, path=os.path.join(ROOT, "rom", "etrian-odyssey.nds")):
        self.d = d = open(path, "rb").read()
        u32 = lambda o: struct.unpack_from("<I", d, o)[0]
        self.arm9_rom, _, self.arm9_ram, self.arm9_size = struct.unpack_from("<4I", d, 0x20)
        fnt, self.fat = u32(0x40), u32(0x48)
        self.files = {}

        def walk(i, path):
            off, first = struct.unpack_from("<IH", d, fnt + 8 * (i & 0xFFF))
            p = fnt + off
            while d[p]:
                n = d[p] & 127
                name = d[p + 1:p + 1 + n].decode("ascii")
                if d[p] & 128:
                    walk(struct.unpack_from("<H", d, p + 1 + n)[0], path + name + "/")
                    p += 3 + n
                else:
                    self.files[path + name] = first
                    first += 1
                    p += 1 + n
        walk(0xF000, "")

    def raw(self, name):
        a, b = struct.unpack_from("<II", self.d, self.fat + 8 * self.files[name])
        return self.d[a:b]

    def get(self, name):
        b = self.raw(name)
        return unlz(b) if name.endswith(".cmp") else b


if __name__ == "__main__":
    r = Rom()
    if sys.argv[1:2] == ["ls"]:
        for n in sorted(r.files):
            if (sys.argv[2:] or [""])[0] in n:
                b = r.raw(n)
                u = r.get(n)
                print("%7d %7d  %s  %s" % (len(b), len(u), n, u[:16].hex()))
    elif sys.argv[1:2] == ["get"]:
        b = r.get(sys.argv[2])
        open(sys.argv[3], "wb").write(b) if sys.argv[3:] else sys.stdout.buffer.write(b)
    else:
        print(__doc__)
