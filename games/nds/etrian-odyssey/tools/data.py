"""Etrian Odyssey: floor, encounter, F.O.E., item and enemy tables from the cartridge, written as CSV, JSON and maps.

  python3 games/nds/etrian-odyssey/tools/data.py export [DIR]   everything into design/data and design/maps (default)
  python3 games/nds/etrian-odyssey/tools/data.py floor N        one floor as text (1-30)
  python3 games/nds/etrian-odyssey/tools/data.py texts OUT      item and enemy descriptions (not committed: game text)

Formats and what was checked in the game: design/data/README.md. Coordinates are the game's own, 0-based:
x 0-34 to the east, y 0-29 to the south; the lower-screen grid A-F / 1-7 has 5 cells per letter and number.
"""
import csv
import json
import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rom import Rom  # noqa: E402

GAME = os.path.normpath(os.path.join(HERE, ".."))
P = "Data/Param/"
W, HGT = 35, 30
STRATA = ["Emerald Grove", "Primitive Jungle", "Azure Rainforest", "Sandy Barrens", "Lost Shinjuku", "Claret Hollows"]
RESIST = ["slash", "bash", "stab", "fire", "ice", "volt", "death", "ailment", "head", "arm", "leg"]
CLASSES = ["Landsknecht", "Survivalist", "Protector", "Dark Hunter", "Ronin", "Medic", "Alchemist", "Troubadour",
           "Hexer"]
# tile code: (map character, name)
TILES = {
    0: (" ", "outside"), 1: (".", "floor"), 2: ("#", "wall"), 3: ("<", "stairs up"), 4: (">", "stairs down"),
    5: ("^", "shortcut, opened from the south"), 6: ("v", "shortcut, opened from the north"),
    7: ("{", "shortcut, opened from the east"), 8: ("}", "shortcut, opened from the west"),
    9: ("D", "door"), 10: ("d", "door"), 11: ("$", "treasure box"),
    12: ("G", "Geomagnetic Field"), 13: ("n", "sand current north"), 14: ("s", "sand current south"),
    15: ("w", "sand current west"), 16: ("e", "sand current east"), 17: ("F", "floor, F.O.E. start"),
    18: ("o", "crumbling floor (fall to the floor below)"), 19: ("~", "water"), 20: ("E", "elevator"),
    21: ("H", "healing spring"), 22: ("*", "warp"), 23: ("L", "lily pad ride"), 24: ("x", "damage floor"),
}


def tables(rom, name):
    b = rom.get(name)
    n = struct.unpack_from("<I", b, 8)[0]
    return [b[o:] for o in struct.unpack_from("<%dI" % n, b, 16)]


def records(t):
    """Fixed-size records of a TBL1 table."""
    head, size, rec = struct.unpack_from("<III", t, 4)
    return [t[head + i:head + i + rec] for i in range(0, size // rec * rec, rec)]


def text(b, o):
    s = ""
    while True:
        c = struct.unpack_from("<H", b, o)[0]
        o += 2
        if not c:
            return s
        s += chr(c + 0x1F) if c < 0x60 else "\n" if c == 0x8001 else "%" if c == 0x61 else ""


def strings(rom, name):
    """MTBL string table: list indexed by id."""
    t = tables(rom, name)[0]
    head, _, n = struct.unpack_from("<III", t, 4)
    return [text(t, o + head) if o > 1 else "" for o in struct.unpack_from("<%dI" % n, t, head)]


u16 = lambda b, o, n=None: struct.unpack_from("<H", b, o)[0] if n is None else struct.unpack_from("<%dH" % n, b, o)
u32 = lambda b, o, n=None: struct.unpack_from("<I", b, o)[0] if n is None else struct.unpack_from("<%dI" % n, b, o)


def drop_condition(c):
    """Condition of the third drop (program at 020724D8, table at 020C2374): the killing blow or the state at death."""
    how = ["slash", "bash", "stab", "slash, bash or stab", "fire", "ice", "volt"]
    if c == 255:
        return ""
    if c < 7:
        return "killed by " + how[c]
    if c < 14:
        return "not killed by " + how[c - 7]
    if c < 20:
        return ["poisoned", "killed by instant death", "head bound", "arms bound", "legs bound",
                "head, arms and legs bound"][c - 14]
    if 0x41 <= c <= 0x80:
        return "killed by round %d" % (c - 0x40)
    if c > 0x80:
        return "killed by its own round %d" % (c - 0x80)
    return c


class Data:
    def __init__(self):
        self.rom = r = Rom()
        self.item = strings(r, P + "ItemName.cmp")
        self.enemy = strings(r, P + "EnemyName.mbb")
        self.enemy_rec = records(tables(r, P + "EnemyData.tbb")[0])
        self.maps = [r.get("Data/MapDat/Ymd/MapB%02d_ymd.cmp" % f)[16:16 + 16 * W * HGT] for f in range(1, 31)]
        enc = tables(r, P + "EncountData.tbb")
        self.formation = [[i for i in u16(x, 8, 8) if i] for x in records(enc[0])]
        self.zone = [[(v[i], v[i + 1]) for i in (4, 6, 8)] for v in (u16(x, 0, 10) for x in records(enc[1]))]
        f = tables(r, P + "FEnemyData.tbb")
        self.foe = records(f[0])
        self.foe_floor = [[u32(x, 0) for x in records(t)] for t in f[2:32]]    # f[1] is a test floor

    def cell(self, floor, x, y):
        return self.maps[floor - 1][16 * (y * W + x):][:16]

    def cells(self, floor):
        for y in range(HGT):
            for x in range(W):
                yield x, y, self.cell(floor, x, y)

    def iname(self, i):
        return self.item[i] if i < len(self.item) and self.item[i] else "#%d" % i

    # ---- enemies
    def enemies(self):
        where = {}
        for f in range(1, 31):
            for z in {c[6] for _, _, c in self.cells(f) if c[1] and c[5]}:
                for form, pct in self.zone[z]:
                    if pct:
                        for e in self.formation[form]:
                            where.setdefault(e, set()).add(f)
        foes = {}
        for f, ids in enumerate(self.foe_floor, 1):
            for i in ids:
                if f and i:
                    foes.setdefault(u32(self.foe[i], 0), set()).add(f)
        for i, b in enumerate(self.enemy_rec):
            name = self.enemy[i] if i < len(self.enemy) else ""
            if not name or re.match(r"Dumm?y", name):
                continue
            atk, df, agi, luc, tec = u16(b, 8, 5)
            row = {"id": i, "name": name, "kind": {1: "normal", 2: "F.O.E.", 3: "boss"}.get(u32(b, 4), u32(b, 4)),
                   "codex": b[90], "level": u16(b, 56), "hp": u32(b, 0), "atk": atk, "def": df, "agi": agi,
                   "stat4": luc, "stat5": tec, "exp": u32(b, 52),
                   "attack_type": ["slash", "bash", "stab"][b[50]] if b[50] < 3 else b[50], "accuracy": b[51]}
            row.update(zip(["dmg_" + r for r in RESIST], u16(b, 18, 11)))
            for k in range(3):
                d = u16(b, 40 + 2 * k)
                row["drop%d" % (k + 1)] = self.iname(d) if d else ""
                row["drop%d_pct" % (k + 1)] = b[46 + k] if d else ""
            row["drop3_condition"] = drop_condition(b[49]) if u16(b, 44) else ""
            row["floors"] = floors(where.get(i, ()))
            row["foe_floors"] = floors(foes.get(i, ()))
            yield row

    # ---- items
    def recipes(self):
        out = {}
        for b in records(tables(self.rom, P + "ItemCompound.tbb")[0]):
            m = [(u16(b, 2 + 2 * k), b[12 + k]) for k in range(5) if u16(b, 2 + 2 * k)]
            if m:
                out[u16(b, 0)] = m
        return out

    def equipment(self):
        rec = self.recipes()
        kinds = {1: "sword", 2: "staff", 3: "axe", 4: "katana", 5: "bow", 6: "whip"}
        for b in records(tables(self.rom, P + "Item.tbb")[0]):
            i = u16(b, 0)
            if not self.item[i]:
                continue
            v = struct.unpack_from("<20b", b, 12)
            kind = kinds.get(b[10], {8: "armor", 9: "shield", 10: "helm", 11: "gloves", 12: "boots",
                                     13: "accessory"}.get(b[10], b[10]))
            row = {"id": i, "name": self.item[i], "kind": kind, "atk": u16(b, 4), "def": u16(b, 8)}
            row["damage_type"] = "" if i >= 1000 else ["slash", "bash", "stab"][b[2]]
            row["element"] = {3: "fire", 4: "ice", 5: "volt"}.get(b[3], "")
            row.update(zip(["str", "vit", "agi", "luc", "tec", "hp", "tp"], v[11:18]))
            row["boost_rate"] = v[18]
            row.update(zip(["res_" + r for r in RESIST], [-x for x in v[:11]]))
            row["buy"], row["sell"] = u32(b, 32), u32(b, 36)
            mask = u16(b, 40)
            row["classes"] = "all" if mask & 0x1FF == 0x1FF else " / ".join(
                c for k, c in enumerate(CLASSES) if mask >> k & 1)
            row["class_mask"] = "%04x" % mask
            row["shop_needs"] = " + ".join("%d %s" % (n, self.iname(m)) for m, n in rec.get(i, []))
            yield row

    def other_items(self):
        rec, src = self.recipes(), {}
        for e in self.enemy_rec:
            for k in range(3):
                if u16(e, 40 + 2 * k):
                    src.setdefault(u16(e, 40 + 2 * k), []).append(e)
        used = {}
        for i, ms in rec.items():
            for m, _ in ms:
                used.setdefault(m, []).append(self.iname(i))
        drop = {}
        for r in self.enemies():
            for k in "123":
                drop.setdefault(r["drop" + k], []).append(r["name"])
        gather = {}
        for g in self.gathering():
            for k in "123":
                gather.setdefault(g["item" + k], set()).add("%s B%dF" % (g["skill"], g["floor"]))
        for b in records(tables(self.rom, P + "Item.tbb")[1]):
            i = u16(b, 0)
            if not self.item[i]:
                continue
            n = self.item[i]
            yield {"id": i, "name": n,
                   "kind": "material" if i < 4279 else "consumable" if i < 4333 else "event",
                   "buy": u32(b, 16) & 0xFFFF, "sell": u32(b, 20),
                   "hp": u16(b, 6), "tp": u16(b, 8), "boost": u16(b, 10), "effect": u16(b, 2), "power": u16(b, 4),
                   "dropped_by": ", ".join(dict.fromkeys(drop.get(n, []))),
                   "gathered": ", ".join(sorted(gather.get(n, []))),
                   "unlocks": ", ".join(used.get(i, [])),
                   "shop_needs": " + ".join("%d %s" % (c, self.iname(m)) for m, c in rec.get(i, []))}

    # ---- encounters
    def zones(self):
        for f in range(1, 31):
            count = {}
            for _, _, c in self.cells(f):
                if c[1] and c[5]:
                    count.setdefault(c[6], []).append(c[1])
            for z, d in sorted(count.items()):
                row = {"floor": f, "zone": z, "cells": len(d), "danger_min": min(d), "danger_max": max(d)}
                for k, (form, pct) in enumerate(self.zone[z], 1):
                    row["group%d" % k] = form
                    row["group%d_pct" % k] = pct
                    row["group%d_enemies" % k] = self.group(form)
                yield row

    def group(self, form):
        return " + ".join(self.enemy[e] for e in self.formation[form])

    def foes(self):
        for f, ids in enumerate(self.foe_floor, 1):
            for i in ids:
                b = self.foe[i]
                if not i:
                    continue
                pos = [p for p in (u32(b, 8 + 8 * k, 2) for k in range(3)) if p[0] < W]
                e = u32(b, 0)
                yield {"floor": f, "record": i, "enemy_id": e, "enemy": self.enemy[e],
                       "kind": {1: "normal", 2: "F.O.E.", 3: "boss"}.get(u32(self.enemy_rec[e], 4), ""),
                       "x": pos[0][0] if pos else "", "y": pos[0][1] if pos else "",
                       "other_starts": " ".join("%d,%d" % p for p in pos[1:]),
                       "facing": "NESW"[u32(b, 4)] if u32(b, 4) < 4 else u32(b, 4),
                       "on_start_tile": bool(pos) and any(self.cell(f, *p)[0] == 17 for p in pos),
                       "both_conditions": u32(b, 32), "spawn1": u32(b, 36), "spawn2": u32(b, 48),
                       "hours": self.foe_hours(b), "respawn_days": b[236]}

    @staticmethod
    def foe_hours(b):
        """Hours an F.O.E. is out, empty = always: spawn condition 6 = period of the day, leaves at an hour (kind 1)."""
        period = [u16(b, o + 4) for o in (36, 48) if u32(b, o) == 6]
        leave = [u16(b, o + 4) for o in (60, 68) if u32(b, o) == 1]
        return "%d-%d" % ([5, 10, 16, 18][min(period)], leave[0]) if period and leave else ""

    def gathering(self):
        for skill, n in (("Chop", "Cut"), ("Mine", "Mining"), ("Take", "Pick")):
            for b in records(tables(self.rom, P + "SkillItem%sData.tbb" % n)[0]):
                it, pct = u16(b, 8, 3), u16(b, 14, 3)
                row = {"skill": skill, "point": b[0], "floor": b[4] + 1, "x": b[5], "y": b[6]}
                for k in range(3):
                    row["item%d" % (k + 1)], row["item%d_pct" % (k + 1)] = self.iname(it[k]), pct[k]
                yield row

    # ---- floors
    def features(self, f):
        for x, y, c in self.cells(f):
            t = c[0]
            row = {"floor": f, "x": x, "y": y, "type": TILES[t][1], "to_floor": "", "to_x": "", "to_y": "", "content": ""}
            if t in (0, 1, 2, 17, 18, 19, 24, 13, 14, 15, 16):
                continue
            if t in (3, 4):
                town = t == 3 and f == 1
                row["to_floor"] = "town" if town else f + (1 if t == 4 else -1)
                if not town:
                    row["to_x"], row["to_y"] = c[9], c[10]
            elif t in (22, 23) and (c[9] or c[10]):
                row["to_floor"], row["to_x"], row["to_y"] = f, c[9], c[10]
            elif t == 11:
                v = u16(c, 12)
                row["content"] = "%d en" % v if c[15] >> 4 == 2 else self.iname(v)
            yield row

    def events(self, f):
        """Trigger squares of the floor's event script: 24-byte entries after a 16-byte header."""
        try:
            b = self.rom.get("Data/Event/DUN_%02dF.cmp" % f)
        except KeyError:
            return
        for k in range(u32(b, 4)):
            e = b[16 + 24 * k:40 + 24 * k]
            yield {"floor": f, "event": k, "x": e[2], "y": e[3], "raw": e.hex()}

    def grid(self, f):
        rows = ["".join(TILES[self.cell(f, x, y)[0]][0] for x in range(W)) for y in range(HGT)]
        return rows

    def floor_text(self, f):
        g = [list(r) for r in self.grid(f)]
        for p in self.gathering():
            if p["floor"] == f:
                g[p["y"]][p["x"]] = {"Chop": "c", "Mine": "m", "Take": "t"}[p["skill"]]
        rows = ["".join(r).rstrip() for r in g]
        while rows and not rows[-1].strip():
            rows.pop()
        out = ["B%dF - stratum %d, %s" % (f, (f - 1) // 5 + 1, STRATA[(f - 1) // 5]),
               "    " + "".join(str(x // 10) if x % 10 == 0 else " " for x in range(W)).rstrip(),
               "    " + "".join(str(x % 10) for x in range(W))]
        out += ["%2d  %s" % (y, r) for y, r in enumerate(rows)]
        for r in self.features(f):
            if r["to_floor"] != "" or r["content"]:
                to = "" if r["to_floor"] == "" else " -> town" if r["to_floor"] == "town" else \
                    " -> B%dF (%s,%s)" % (r["to_floor"], r["to_x"], r["to_y"])
                out.append("  (%d,%d) %s%s%s" % (r["x"], r["y"], r["type"], to, ": " + r["content"] if r["content"] else ""))
        for p in self.gathering():
            if p["floor"] == f:
                out.append("  (%d,%d) %s point: %s" % (p["x"], p["y"], p["skill"], ", ".join(
                    "%s %d%%" % (p["item%d" % k], p["item%d_pct" % k]) for k in (1, 2, 3))))
        for e in self.foes():
            if e["floor"] == f and e["x"] != "":
                out.append("  (%d,%d) %s%s" % (e["x"], e["y"], e["enemy"], " (%s)" % e["kind"] if e["on_start_tile"]
                                                    else " (placed by a quest or event, or patrol start off the F tile)"))
        return "\n".join(out) + "\n"


def floors(s):
    """{1,2,3,7} -> 'B1F-B3F B7F'"""
    s, out = sorted(s), []
    for f in s:
        if out and out[-1][1] == f - 1:
            out[-1][1] = f
        else:
            out.append([f, f])
    return " ".join("B%dF" % a if a == b else "B%dF-B%dF" % (a, b) for a, b in out)


def write(path, rows):
    rows = list(rows)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("%-28s %4d rows" % (os.path.basename(path), len(rows)))


def picture(d, f, path, s=12):
    from PIL import Image, ImageDraw
    col = {1: "#3b6ea5", 17: "#3b6ea5", 2: "#10243c", 9: "#e0a030", 10: "#e0a030", 11: "#f2d13c", 12: "#e85fb0",
           3: "#ffffff", 4: "#ffffff", 19: "#1f3f9a", 23: "#ff9ec6", 24: "#a33a3a", 18: "#7a5a3a", 20: "#b0b0c8",
           21: "#54d6c2", 22: "#a860e0"}
    col.update({k: "#8fd06a" for k in (5, 6, 7, 8)})
    col.update({k: "#b99a5a" for k in (13, 14, 15, 16)})
    im = Image.new("RGB", (W * s, HGT * s), "#0a0f18")
    dr = ImageDraw.Draw(im)
    for x, y, c in d.cells(f):
        if c[0]:
            dr.rectangle([x * s, y * s, x * s + s - 2, y * s + s - 2], fill=col[c[0]])
            ch = {3: "<", 4: ">", 5: "^", 6: "v", 7: "<", 8: ">", 11: "$", 12: "G", 13: "^", 14: "v", 15: "<", 16: ">",
                  20: "E", 21: "H", 22: "*", 23: "L"}.get(c[0])
            if ch:
                dr.text((x * s + 3, y * s - 1), ch, fill="black")
    for p in d.gathering():
        if p["floor"] == f:
            x, y = p["x"] * s, p["y"] * s
            dr.ellipse([x + 1, y + 1, x + s - 3, y + s - 3], fill={"Chop": "#d08040", "Mine": "#d0d0d0", "Take": "#70e070"}[p["skill"]])
    for e in d.foes():
        if e["floor"] == f and e["on_start_tile"]:
            x, y = e["x"] * s, e["y"] * s
            dr.polygon([(x + s // 2 - 1, y), (x + s - 2, y + s - 2), (x, y + s - 2)], fill="#ff4030")
    im.save(path, optimize=True)


def export(d, out):
    data, maps = os.path.join(out, "data"), os.path.join(out, "maps")
    os.makedirs(data, exist_ok=True)
    os.makedirs(maps, exist_ok=True)
    write(data + "/enemies.csv", d.enemies())
    write(data + "/equipment.csv", d.equipment())
    write(data + "/items.csv", d.other_items())
    write(data + "/encounter_groups.csv", ({"group": i, "enemies": d.group(i), "enemy_ids": " ".join(map(str, g))}
                                           for i, g in enumerate(d.formation) if g))
    write(data + "/encounter_zones.csv", d.zones())
    write(data + "/foes.csv", d.foes())
    write(data + "/gathering.csv", d.gathering())
    write(data + "/floor_features.csv", (r for f in range(1, 31) for r in d.features(f)))
    write(data + "/floor_events.csv", (r for f in range(1, 31) for r in d.events(f)))
    js = {"size": [W, HGT], "tiles": {str(k): v[1] for k, v in TILES.items()}, "floors": [
        {"floor": f, "tiles": [[d.cell(f, x, y)[0] for x in range(W)] for y in range(HGT)],
         "danger": [[d.cell(f, x, y)[1] for x in range(W)] for y in range(HGT)],
         "zone": [[d.cell(f, x, y)[6] for x in range(W)] for y in range(HGT)]} for f in range(1, 31)]}
    s = json.dumps(js, separators=(",", ":"))
    open(data + "/floors.json", "w").write(s.replace("],[", "],\n[").replace('{"floor"', '\n{"floor"') + "\n")
    legend = "Legend: " + "  ".join("%s %s" % (c, n) for c, n in TILES.values() if c not in " .#") + \
        "  c Chop  m Mine  t Take\n"
    with open(maps + "/floors.txt", "w") as fh:
        fh.write(legend + "\n" + "\n".join(d.floor_text(f) for f in range(1, 31)))
    for f in range(1, 31):
        picture(d, f, maps + "/b%02df.png" % f)
    print("floors.json, maps/floors.txt, 30 map pictures")


def main():
    a = sys.argv[1:] or ["-h"]
    if a[0] == "export":
        export(Data(), a[1] if len(a) > 1 else os.path.join(GAME, "design"))
    elif a[0] == "floor":
        print(Data().floor_text(int(a[1])))
    elif a[0] == "texts":
        d = Data()
        info, einfo = strings(d.rom, P + "ItemInfo.cmp"), strings(d.rom, P + "EnemyInfo.mbb")
        with open(a[1], "w") as fh:
            for i, n in enumerate(d.item):
                if n:
                    fh.write("item %d %s: %s\n" % (i, n, info[i].replace("\n", " ")))
            for i, t in enumerate(einfo):
                if t and i < len(d.enemy) and d.enemy[i]:
                    fh.write("enemy %d %s: %s\n" % (i, d.enemy[i], t.replace("\n", " ")))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
