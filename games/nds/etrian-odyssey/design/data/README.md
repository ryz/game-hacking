# Etrian Odyssey - exported data

Written by `python3 games/nds/etrian-odyssey/tools/data.py export` from the USA cartridge (`rom/etrian-odyssey.nds`,
files `Data/Param/*`, `Data/MapDat/Ymd/*`, `Data/Event/DUN_*`). Do not edit by hand. Names and numbers only: the
descriptions (item texts, monster codex) are game prose and stay out; `data.py texts work/eo/texts.txt` prints them.

| File | Content |
|---|---|
| `enemies.csv` | 139 named enemies: level, HP, stats, damage taken per type in percent, drops, EXP, floors |
| `equipment.csv` | 244 weapons, armour pieces and accessories: stats, resistances, price, classes, shop materials |
| `items.csv` | 285 materials, consumables and event items: price, effect, who drops it, where it is gathered, what it unlocks |
| `encounter_groups.csv` | 313 enemy formations by number |
| `encounter_zones.csv` | per floor every encounter zone: three groups with their chance, number of cells, danger values |
| `foes.csv` | 312 F.O.E. and boss placements: floor, start square(s), facing, spawn conditions, hours, respawn days |
| `gathering.csv` | 72 Chop, Mine and Take points with their three items and chances |
| `floor_features.csv` | stairs with destination, boxes with content, doors, shortcuts, warps, springs, fields, elevators |
| `floor_events.csv` | 386 trigger squares of the floor scripts (`raw` = the script's own entry, not decoded) |
| `floors.json` | the 30 floors as 35 x 30 grids: tile code, danger value, encounter zone |
| `../maps/floors.txt`, `../maps/bNNf.png` | the same floors as text maps with lists, and drawn |

`shortcut, opened from the ...` is a one-way passage: it stays closed from the other side (`../progression.md`). The hidden paths
that open for good are scripts: pairs of squares in `floor_events.csv` with the same flag.

Coordinates: x 0-34 to the east, y 0-29 to the south, as the game stores them.

## What the columns mean
- `dmg_*`: damage taken in percent (100 normal, 200 weak, 0 immune); `dmg_death` to `dmg_leg` the same for instant
  death, status ailments and binds.
- `drop*_pct`: chance as stored. The third drop is the conditional one; `drop3_condition` says when it can
  come (empty = always). One item per enemy at most, rolled 3, 2, 1: `../combat.md`, Rewards.
- `stat4`, `stat5`: two stats without a confirmed meaning (probably LUC and TEC, the order equipment uses).
- `danger` in the zones and `floors.json`: how fast the encounter gauge fills on that square; 0 = no fights.
- `foes.csv` `on_start_tile` False: the record starts off the map's F.O.E. squares (quests, events, called help).
  `spawn1`, `spawn2` are raw codes (1 always, 3 flag, 4 party in an area, 6 period of the day), `both_conditions` 1 = both
  needed; `hours` empty = always; `respawn_days` midnights until it is back. Until 2027-01-02 `spawn1` was wrongly called `movement`. Record numbers no floor lists are left out.
- `res_*` in the equipment: percent resistance; `boost_rate` percent; `class_mask` the raw class bits.
- `effect`, `power` in the items: raw effect number and strength. `buy` 0 = not sold by the shop.
- `kind` normal in `foes.csv`: a normal enemy walking the map as an F.O.E.

## Checked against the game (2026-12-29)
| What | How | Result |
|---|---|---|
| Equipment | stats, HP/TP, ATK/DEF against the numbers in the item descriptions | 1941 values, no difference |
| Stairs | every stair lands next to its counterpart on the other floor | 136 of 136 |
| Gathering points | lie on floor squares | 72 of 72 |
| Boxes | opened on B2F, B3F, B8F, B14F, B22F, B27F | 6 of 6 as listed |
| Encounters | fights started on B2F, B7F, B13F, B17F, B23F, B29F | consistent with the zone's groups |
| Enemy ATK, DEF, AGI | field changed in memory, then damage dealt, damage taken, who acts first | confirmed |
| Tile codes | one square of each kind approached or stepped on | all but plain doors 9/10 told apart |

Not checked: accuracy, the encounter gauge formula, the
codes marked raw. Some records are leftovers that the game may never use (enemies without a floor in `floors`
or `foe_floors`).
