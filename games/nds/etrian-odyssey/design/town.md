# Etrian Odyssey - the town

What each place in Etria is for, and its prices and limits. Marks: **(verified)** tried in play, mostly with levels and
money set in memory; **(code)** read in the program; **(text)** from the menu's own help lines, not tried.
The plaza is a menu of seven places. Going from one to another costs nothing. Money is called ental (en).

| Place | Services | Job in the loop |
|---|---|---|
| The Rooster Inn | Sleep, Nap, Talk, Save | heal HP and TP, set the clock, save |
| Ceft Apothecary | Revive, Buy medicine, Talk | undo death and petrification, medicine |
| Shilleka's Goods | Buy, Sell, Talk | turns finds into money and into new stock; the main income |
| Golden Deer Pub | Accept quests, Report results, Talk, ask for information | optional quests |
| Explorers Guild | Register, Organize, Formation, Talk | roster, party, respec, retirement |
| Radha Hall | Accept missions, Report results, Report discoveries, Talk | story missions, the two catalogues |
| Forest Entrance | Labyrinth, Geomagnetic Field | the way in: B1F or warp to a stratum |

## The Rooster Inn
- Sleep: to 5 am. Nap: to 6 pm, grey when it is 6 pm. Same price, both fill HP and TP **(verified)**.
- Price: 2 en per level of a member, 3 en per level from level 30 on **(verified)**. Only the first four members of the formation
  are counted; the fifth is free: five at level 1 pay 8 en, a level 70 in fifth place changes nothing, in first place 216 en
  **(verified)**. So the highest level sleeps free in the last place.
- Refused without enough money, no free bed **(verified)**. Dead members stay dead **(verified)**.
- Save is free. Geomagnetic Fields offer a save too **(text)**.

## Ceft Apothecary
| Member's level | Dead | Petrified |
|---|---|---|
| 1-5 | 30 en | 20 en |
| 6-29 | 10 en per level | 5 en per level |
| 30 and up | 15 en per level, at most 500 | 10 en per level, no limit (700 at level 70) |

- **(verified)** at levels 1, 10, 30, 40 and 70, the rest **(code)**. One member at a time; a revived one has half the HP
  (13 of 26) **(verified)**.
- New medicine appears when the right finds are sold at Shilleka's **(text)**.

## Shilleka's Goods
Weapons, armor, accessories and items. Rules for prices, stock and selling: systems.md, "Money and shop" and "Full bag".

## Golden Deer Pub
Closed for work until the first mission is done **(verified)**. 72 of the quest texts name a reward: 37 money, 35 goods or something else
**(data)**. A quest can be given up **(text)**.

## Explorers Guild
- Register: up to 16 adventurers **(verified)**. Formation sets the party of 1 to 5. Details: [party.md](party.md).
- Organize has three choices. Dead or petrified members cannot be dismissed or retired **(text)**.
  - Leave: gone at once.
  - Rest, from level 30: 10 levels lower, all skills back to 0 **(verified)**; the points can be spent again, less the 10
    of the lost levels, and EXP is set to the start of the new level **(code)**.
  - Retire, from level 30: the member is replaced by a new one, name and class asked anew, at level 1 with bonuses and
    outside the party **(verified)**. The worn equipment is lost **(text)**.

| Retired at level | Extra skill points (on top of 3) | Extra stat points |
|---|---|---|
| 30-39 | 2 | 1 |
| 40-49 | 3 | 1 |
| 50-59 | 4 | 2 |
| 60-69 | 5 | 2 |
| 70 | 6 | 3 |

30 and 70 **(verified)** with a Landsknecht (STR), the rest **(code)**. The stat goes by the class of the retired member, not the new one
**(code)**: Landsknecht, Dark Hunter, Ronin STR; Protector VIT; Survivalist AGI; Medic, Alchemist, Hexer TEC; Troubadour
LUC (class numbers 0 to 8 are Landsknecht, Survivalist, Protector, Dark Hunter, Ronin, Medic, Alchemist, Troubadour, Hexer, by their skill lists). The program has steps for levels above 70, which nobody can reach.

## Radha Hall
Missions open the Labyrinth: the first one is needed to leave the first area of B1F **(verified)**. Report discoveries opens the
Monstrous Codex and the Item Compendium, unknown entries are "???" **(verified)**.

## Forest Entrance
Enter at B1F, or warp to strata 2 to 6 once their Geomagnetic Field is known **(verified)**: progression.md.
