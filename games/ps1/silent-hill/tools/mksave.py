"""usage: mksave.py OUT [options]
Writes a memory card image (128 KiB, the `.sav` that `sav:NAME` loads) whose Silent Hill save puts Harry where the
options say; CONTINUE on the title then loads that area through the game's own load path (overlay, room, creatures,
lighting as the game sets them up). Starts from games/ps1/silent-hill/saves/01_first_save.sav (Cafe 5to2, save 1)
and changes only what is asked; the save's XOR checksum (s_Savegame_Footer) is recomputed.
Layout (fan decompilation, include/bodyprog/savegame.h, s_Savegame 0x27C bytes; in RAM at 800BCA34, on this card
at 0x2380): items[40] (id, count, command, index), +A4 mapIdx (e_MapIdx: 3 school 1F, 4 school 2F, 5 Otherworld
school 1F, 6 Otherworld school 2F/roof, 8 boss, 10 Old Silent Hill ...), +A6 save count, +A8 location id, +A9 paper
map, +AA equipped weapon, +AB slot count, +AC item toggles (bit 1 = flashlight off), +164 maps owned, +168 event flags
(flag n = bit n%32 of word n/32), +240 health, +244 x, +248 heading (0-FFF, 0 = +z), +24C z (Q19.12).
Options:
  --map N            map overlay index (decimal)
  --pos X Z          position in game units (floats, 1.0 = 4096)
  --rot HEX          heading, 0-FFF hex (0 north/+z, 400 east)
  --flags LIST       event flags to set, e.g. 1-53,146 (decimal, ranges allowed)
  --clear LIST       event flags to clear
  --items LIST       replace the inventory: id:count,... (decimal or 0x hex ids; see items.h e_InvItemId)
  --equip ID         equipped weapon id (0 = none)
  --paper N          paper map shown by triangle
  --maps HEX         maps owned bit field (+164)
  --hp F             health (100.0 full)
  --light on|off     flashlight state
  --count N          save count
  --out-dir DIR      default rom/saves/silent-hill (experiments); games/ps1/silent-hill/saves for committed saves
  mksave.py --table [NAME ...]   (re)writes the committed warp saves listed in tools/warps.txt (`name | options`;
                     a line `defaults | options` is put in front of every later line's options) into saves/
Run from the repo root."""
import sys, os, struct, argparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
BASE = os.path.join(ROOT, 'games', 'ps1', 'silent-hill', 'saves', '01_first_save.sav')
OFF, SIZE = 0x2380, 0x27C


def ranges(s):
    out = []
    for part in (s or '').split(','):
        if not part:
            continue
        if '-' in part:
            a, b = part.split('-')
            out += range(int(a), int(b) + 1)
        else:
            out.append(int(part))
    return out


def table(names):
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, '..', 'saves')
    defaults = []
    for line in open(os.path.join(here, 'warps.txt')):
        line = line.split('#')[0].strip()
        if not line:
            continue
        name, opts = [v.strip() for v in line.split('|', 1)]
        if name == 'defaults':
            defaults = opts.split()
            continue
        if names and name not in names:
            continue
        main([name] + defaults + opts.split() + ['--out-dir', out])


def main(argv=None):
    ap = argparse.ArgumentParser(usage=__doc__)
    ap.add_argument('out')
    ap.add_argument('--base', default=BASE)
    ap.add_argument('--map', type=int)
    ap.add_argument('--pos', nargs=2, type=float)
    ap.add_argument('--rot')
    ap.add_argument('--flags')
    ap.add_argument('--clear')
    ap.add_argument('--items')
    ap.add_argument('--equip', type=lambda v: int(v, 0))
    ap.add_argument('--paper', type=int)
    ap.add_argument('--maps')
    ap.add_argument('--hp', type=float)
    ap.add_argument('--light', choices=['on', 'off'])
    ap.add_argument('--count', type=int)
    ap.add_argument('--out-dir', default=os.path.join(ROOT, 'rom', 'saves', 'silent-hill'))
    a = ap.parse_args(argv)
    card = bytearray(open(a.base, 'rb').read())
    g = bytearray(card[OFF:OFF + SIZE])
    foot = card[OFF + SIZE:OFF + SIZE + 4]
    x = 0
    for b in g:
        x ^= b
    assert foot[0] == x and foot[2:4] == b'\xdc\xdc', 'base card has no valid save at 0x2380'
    if a.map is not None:
        g[0xA4] = a.map
    if a.pos:
        struct.pack_into('<i', g, 0x244, round(a.pos[0] * 4096))
        struct.pack_into('<i', g, 0x24C, round(a.pos[1] * 4096))
    if a.rot:
        struct.pack_into('<h', g, 0x248, int(a.rot, 16) & 0xFFF)
    for n in ranges(a.flags):
        w = struct.unpack_from('<I', g, 0x168 + 4 * (n // 32))[0] | (1 << (n % 32))
        struct.pack_into('<I', g, 0x168 + 4 * (n // 32), w)
    for n in ranges(a.clear):
        w = struct.unpack_from('<I', g, 0x168 + 4 * (n // 32))[0] & ~(1 << (n % 32))
        struct.pack_into('<I', g, 0x168 + 4 * (n // 32), w)
    if a.items is not None:
        items = [tuple(int(v, 0) for v in it.split(':')) for it in a.items.split(',') if it]
        for i in range(40):
            g[4 * i:4 * i + 4] = bytes([items[i][0], items[i][1], 0, 0]) if i < len(items) else b'\xff\x00\x00\x00'
        g[0xAB] = max(g[0xAB], (len(items) + 1) // 2 * 2)
    if a.equip is not None:
        g[0xAA] = a.equip
    if a.paper is not None:
        g[0xA9] = a.paper
    if a.maps:
        struct.pack_into('<I', g, 0x164, int(a.maps, 16))
    if a.hp is not None:
        struct.pack_into('<i', g, 0x240, round(a.hp * 4096))
    if a.light:
        t = struct.unpack_from('<I', g, 0xAC)[0]
        t = (t & ~2) if a.light == 'on' else (t | 2)
        struct.pack_into('<I', g, 0xAC, t)
    if a.count is not None:
        struct.pack_into('<h', g, 0xA6, a.count)
    x = 0
    for b in g:
        x ^= b
    card[OFF:OFF + SIZE] = g
    card[OFF + SIZE] = card[OFF + SIZE + 1] = x
    os.makedirs(a.out_dir, exist_ok=True)
    path = os.path.join(a.out_dir, a.out + '.sav')
    open(path, 'wb').write(card)
    print(path, 'map', g[0xA4], 'pos', struct.unpack_from('<i', g, 0x244)[0] / 4096,
          struct.unpack_from('<i', g, 0x24C)[0] / 4096, 'rot %03x' % struct.unpack_from('<h', g, 0x248)[0])


if __name__ == '__main__':
    if '--table' in sys.argv:
        table([v for v in sys.argv[1:] if v != '--table'])
    else:
        main()
