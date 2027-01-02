# Etrian Odyssey - getting into, out of and through the Labyrinth

Marks: **(verified)** tried in play, some with items, positions or flags set in memory; **(code)** read in the program; **(data)**
read in its tables; **(text)** only the game's wording.

## In short
There is no floor select. A trip starts at B1F or at the first floor of a stratum whose Geomagnetic Field is known, so the
start points are B1F, B6F, B11F, B16F, B21F and B26F. Every other floor is reached on foot.

## Ways in (Forest Entrance)
| Choice | Leads to | Condition |
|---|---|---|
| Yggdrasil Labyrinth | always B1F (6,19) **(verified)** | the first mission must be accepted; before that a soldier turns the party away **(verified)** |
| Geomagnetic Field | a list of the known fields, 2nd to 6th stratum: B6F, B11F, B16F, B21F, B26F **(verified)** list and B11F, **(code)** the others | field examined once; with none: "That is unavailable to you now" **(verified)** |

- The field is registered the moment its menu opens (A in front of it), even if the player then picks Ignore it
  **(verified)**. Walking past does nothing. No payment, no level check.
- The 1st stratum has a name in the list but no field, so it never shows up.
- Registration belongs to the guild, not to the members **(code)**: the text "You cannot go with these members" exists, each member
  even carries an own copy of the flags, but nothing reads it.

## Ways out
| Way | Where | Cost |
|---|---|---|
| Stairs up on B1F | (6,20) **(verified)** | none |
| Geomagnetic Field, "Return to town" | the five fields **(verified)** | none; the field also saves **(text)** |
| Warp Wire | anywhere outside fights **(verified)** on B1F | the item, 100 en; not in the shop's list at the start of the game **(verified)**, when it comes is open |

Nothing else leads out. A lost fight is Game Over, not a return to town (combat.md). On floors 2 to 5 of a stratum without
a Warp Wire the party has to walk back to a field (or on to the next one).

## Ways to jump inside
| Way | Effect | Cost |
|---|---|---|
| Magnet, or the Alchemist's Warp | to the field the trip **started** from | 250 en (stock needs 3 Scrap Iron), or 15 to 5 TP by level **(data)** |
| The Troubadour's Return | back to the stairs last used, once per stairs **(verified)** B2F to B1F | 10 to 1 TP by level **(data)** |
| Flee of Landsknecht and Protector | out of a fight, to the stairs last used **(code)** | HP |

- **Trap:** "the last Geomagnetic Field used" means used to enter from town. Coming from B1F on foot, the Magnet fails even
  directly in front of a registered field: "You used Magnet, but there was nowhere to travel to" - and is used up **(verified)**.
  Warp takes the same path in the program **(code)**.
- Return has the same flaw: before the first stairs of a trip it fails and the TP are gone **(verified)**.

## Ways to shorten the walk
| Kind | Number | Rule |
|---|---|---|
| Hidden path ("a wall of trees blocks your progress. Continue forth?") | 21, on B1F, B3F, B5F-B8F, B10F-B13F, B17F, B18F, B25F **(data)** | opens from one side only; from the other "you cannot pass through from this side". Once used it works both ways **(verified)** B1F (7,17)-(9,17); the state is a story flag, so it is saved **(code)** |
| One-way passage (`^ v { }` on the maps) | 91, mostly B16F, B17F, B26F **(data)** | never opens from the other side, not even after use **(verified)** B1F (20,9) |
| Elevators, 5th stratum | two shafts B21F-B24F, two B21F-B25F **(data)** | all dead until the device on B21F (6,26) is switched on, then any listed floor can be picked **(code)** |
| Crystal seals | 11 **(data)** | Clear Key (found on B7F) or Violet Key (B13F) **(text)**; they close side areas: the stairs are reached without them as far as checked |

The fields and the elevators skip floors. Hidden paths only shorten a floor.

## What stops the way down
| Where | Gate | Mark |
|---|---|---|
| B1F | the soldier lets nobody through until the marked part of the map is drawn | verified |
| B3F | Ren and Tlachtga block the path until the mission against Fenrir is accepted in Radha Hall | text |
| B5F | Fenrir stands on the only way to the stairs | data: no route around it on the map |
| B15F/B16F | a wall of trees needs the stone tablet, which Radha Hall keeps | text |
| B20F | the forest folk's guardian Iwaopeln; then a hidden path to the stairs | text |
| B25F | a door with a lock, and the boss Etreant | text |
| B30F | three sealed doors before the last boss | text |

Other missions only remind ("It would be best to report ...") **(text)**; whether one of them blocks was not tried. Missions, not levels or
money, gate the game. Not checked: if Cernunos (B10F) and Cotrangl (B15F) can be walked around; the plain map has a route for both.

## What follows for the design
- A stratum is the unit of a trip: up to four floors away from the last safe point, and the next field is the reward.
- The jump items are worded as "last used" but work on "entered by", and they are consumed on failure. A check before
  spending the item would cost nothing and remove the trap.
