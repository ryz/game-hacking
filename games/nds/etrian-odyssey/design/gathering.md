# Etrian Odyssey - gathering: Chop, Mine, Take

Three skills that turn marked squares into materials. Marks: **(verified)** tried in play at the Chop point of B1F (10,16),
with skill levels and the roll set in memory; **(code)** read in the program; **(data)** read in the game's tables.

## What it is for
- Materials to sell and to open new shop stock: 48 of the 52 gathered items open at least one piece of stock, 25 of the 52 come from
  no enemy **(data)**. So at least one member with each skill is needed to see everything the shop has.
- 72 points: 24 Chop (wood, fruit), 26 Mine (ore, fossils), 22 Take (plants), on 21 floors from B1F to B28F **(data)**;
  squares, items and chances in `data/gathering.csv`.

## Who can do it
Skills of 10 levels, one skill point each, no other skill needed first **(data)**.

| Skill | Classes |
|---|---|
| Chop | Survivalist, Medic, Alchemist |
| Mine | Survivalist, Landsknecht, Protector, Ronin, Hexer |
| Take | Survivalist, Dark Hunter, Troubadour |

## How one try works
1. Stand on the square: the corner shows "A Chop" **(verified)**. Without the skill: "The party hasn't the necessary skill".
2. A uses one of the day's uses. It counts even when nothing is found or the bag is full, and the find is lost **(verified)**. It takes no
   time **(verified)**, and the point itself never runs out: the limit belongs to the party, per skill.
3. At most one item per try, or "Found nothing."

- **Uses per day:** 2 per skill level, all members added up, at most 99 **(verified)** for 1, 10 and two members of 3 and 5. At midnight
  they are back (time.md): one Sleep is enough.
- **Find rate:** only the best member's level counts **(verified)**. Each item's chance is multiplied by it and rounded down.

| Level | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Rate in percent | 100 | 102 | 104 | 106 | 110 | 111 | 112 | 113 | 114 | 120 |
| Usual point: common, 50 | 50 | 51 | 52 | 53 | 55 | 55 | 56 | 56 | 57 | 60 |
| second, 25 | 25 | 25 | 26 | 26 | 27 | 27 | 28 | 28 | 28 | 30 |
| rare, 15 | 15 | 15 | 15 | 15 | 16 | 16 | 16 | 16 | 15 | **10** |
| nothing | 10 | 9 | 7 | 6 | 2 | 2 | 0 | 0 | 0 | 0 |

## The flaw at level 10
One roll is compared with the chances added up in order: common, second, rare. Once they pass 100 the rare item, last in line,
gets only what is left. At level 10 a usual point gives the rare item in 10 percent instead of 15, and a 50/30/10 point in 4 instead
of 10. **(verified)**: at B1F (10,16) the same roll gave Red Fruit at level 1 and Hardwood at level 10. A member at
level 10 still brings more tries (20 a day); for rares a lower best level is better per try: 15 to 16 percent up to level 9.
The chances are off by at most one point: the roll has 101 values, 0 to 100 **(code)**.

## What follows for the player
- Uses add up and the rate hardly grows, so points spread over several members are worth as much as in one: a party of five
  Survivalists with one point in each skill has 10 tries a day per skill.
- Benched gatherers give nothing; only the five in the formation count **(code)**. A separate gathering party is possible.
