"""List the overworld entrances (door tiles) and holes of A Link to the Past from the ROM, with names.
Tables as the zelda3 decompilation's assets/extract_resources.py reads them (US ROM):
area words 9BB96F, position words 9BBA71, entrance id bytes 9BBB73 (129 doors); holes 9BB800/9BB826/9BB84C (19).
Names from zelda3 assets/tables.py kEntranceNames if /home/user/zelda3 is present.
  python3 games/snes/link-to-the-past/tools/entrances.py [ROM]
Prints: kind, area (hex), absolute x, y of the door tile (16 px tiles; Link stands below a door), entrance id, name."""
import sys
rom = open(sys.argv[1] if len(sys.argv) > 1 else "rom/link-to-the-past.sfc", "rb").read()
def pc(a): return ((a >> 16) & 0x7F) * 0x8000 + (a & 0x7FFF)
def b(a): return rom[pc(a)]
def w(a): return rom[pc(a)] | rom[pc(a) + 1] << 8
names = {}
try:
    sys.path.insert(0, "/home/user/zelda3/assets")
    import tables
    names = dict(enumerate(tables.kEntranceNames))
except Exception:
    pass
def absxy(area, pos):
    tx, ty = (pos >> 1) & 0x3F, (pos >> 7) & 0x3F
    a = area & 0x3F
    return (a % 8) * 0x200 + tx * 16, (a // 8) * 0x200 + ty * 16
for i in range(129):
    area, pos, e = w(0x9BB96F + i * 2), w(0x9BBA71 + i * 2), b(0x9BBB73 + i)
    x, y = absxy(area, pos)
    print("door %02x x=%04x y=%04x ent=%02x %s" % (area, x, y, e, names.get(e, "")))
for i in range(19):
    pos, area, e = w(0x9BB800 + i * 2) + 0x400, w(0x9BB826 + i * 2), b(0x9BB84C + i)
    x, y = absxy(area, pos)
    print("hole %02x x=%04x y=%04x ent=%02x %s" % (area, x, y, e, names.get(e, "")))
