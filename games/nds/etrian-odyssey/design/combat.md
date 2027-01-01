# Combat rules

How a fight is set up, how orders are given and in which order they happen. Marks: **(verified)** seen in play, some
with values set in memory; **(code)** read in the game's program, not reproduced; **(data)** read from its tables.
Checked 2026-12-31 on the first fight of B1F.

## Who takes part
| Rule | Value |
|---|---|
| Party | 1 to 5 members, two rows of three places; a fight with one member runs normally **(verified)** |
| Random fights | 1 to 5 enemies: 31, 97, 123, 45 and 17 of the 313 formations have 1, 2, 3, 4 and 5 **(data)** |
| Upper limit | 13 fighters in all, 8 enemies on screen; enemies that arrive during a fight also need room: the widths together may not pass the 256 pixels of the screen **(code)** |
| Arrivals | F.O.E.s that reach the fight join after a round, up to 6 at once; some enemies call others **(code)** |

## Opening
Checked once, before the first round, in this order **(code)**:
1. A start fixed by the map or event (which ones do this is open).
2. Preemptive: 3 percent, 5 if the party's average level is at least 10 above the enemies', plus each living member's
   Ambush skill (16 to 30). The enemies lose round 1 **(verified)** effect.
3. Blindside: 3 percent; Aware gives its owner a chance to prevent it. The party gets no command menu in round 1
   **(verified)** effect.
4. Otherwise a member with the skill Stagger may stun the enemies.

## Giving orders
- One command per member, in formation order (front row left to right, then back row); then the whole round runs without
  input. Dead members are skipped **(verified)**; asleep, petrified and similar ones as well **(code)**.
- B goes back to the member before; Y shows HP, TP, ATK, DEF and conditions; the cursor remembers each member's last
  command **(verified)**.
- Boost is a switch, not an action: it marks the member with a B, then the member still picks a command **(verified)**.
- Escape is the order of one member, not of the party: every member can try in the same round **(verified)**.
- If the target is dead when the turn comes, a plain attack picks another one **(code)**.

## Turn order
Orders are sorted once at the start of the round, highest first **(verified)** in the action list:
1. **Class.** Always first: skills without a speed value (Front and Back Guard, Parry, the three Anti skills, Bait,
   Blazer, Shocker, Freezer, 1st Turn, Flee and others). Then members whose passive 1st Hit fires (16 to 30 percent per
   round). Then everybody else.
2. **Speed** = (AGI - equipment weight) x action percent / 500, rounded down.
3. **Tie:** a number shuffled anew for every fighter every round.

| Action | Percent |
|---|---|
| Attack, Defend, item, Escape | 100 |
| Skills | 5 (Cure III, level 1) to 110 (one Cloak); the big attacks 20, most 50 to 80 |

- There is no random spread on speed. For a plain attack 5 points of AGI are one step, so differences below a step are
  settled by the shuffle: at level 1 (AGI 6 to 9) everybody has speed 1 and the order is random **(verified)**.
- Defend counts for the whole round, wherever its line of text appears **(code)**.
- The skill 1st Turn gives a chosen member the user's place at the front **(code)**.

## Rows
- A member in the back row has STR and weapon ATK halved unless the weapon is ranged; in return VIT and armour count in
  full, in front only by half **(code)**.
- Enemies choose the row first, front 90 : back 10, changed by skills such as Provoke; inside the row the member with
  the most HP is hit in 60 percent of cases, the next in 30 (40 if there are two), the third in 10 **(code)**. Skills of enemies can use
  other rules.
- If the whole front row is down, the rows change places at the end of the round **(verified)**.

## Boost
- Gauge 0 to 100 per member. Attack +5, skill +7, Defend +3, being hit +2; Boost Up adds 1 to 5 to each **(code)**; attack and
  being hit **(verified)**.
- Usable at 100, spent entirely at the end of the round **(verified)**.
- A plain attack does double damage: 21 instead of 10 **(verified)**. Skills count as 5 levels higher, at most 15 **(code)**.

## Damage, defence, hits
- Damage = (STR + weapon) x type percent - defence, where defence = (VIT + armour) x 50 percent in front, 100 behind
  (enemies 50); then a correction for the level difference and a small random part **(code)**. At least 1 to 5 damage.
- Defend: 70 percent of the damage taken **(code)**.
- Hit chance = accuracy x (AGI + level + 500) / (target's AGI + level + 500), kept within 20 to 100; then head bind and blindness
  x 0.8 each **(code)**. AGI therefore hardly matters for hitting, only for order.
- Critical: 5 percent for the party, 3 for enemies, plus skills; plain attacks only; ignores defence **(code)**.

## Losing turns
Sleep, petrification and stun: no action. Paralysis and terror: 30 percent chance to lose it. Confusion: attacks anybody.
Arm bind: STR x 0.7; leg bind: AGI x 0.7, so it also delays **(code)**.

## Escape
Two rolls per attempt **(code)**; an escape seen **(verified)**:
1. 30 percent + 2 for every earlier attempt in this fight.
2. If that fails: party LUC / party level, rounded down: 9 or more = 100 percent, 6 to 8 = 66, 3 to 5 = 33, less = 0.

So new parties practically always get away, later ones have 30 percent per member and round. Some fights forbid it.

## End
Victory or defeat when a whole side is dead or petrified **(code)**. Defeat: Game Over, back to the title **(verified)**.

## Rewards
Only a won fight pays. Escaping gives nothing, not even for enemies already killed **(verified)**. No fight pays money
**(verified)** for the first fight, **(code)** for the rest: income comes from selling finds and from rewards in town.

**EXP**
- Sum of all kills x the skill Divinity (110 to 130 percent, several owners multiply), divided by the members alive at the end,
  rounded down, at least 1 **(code)**. The first fight gives 24: 4 each for five, 6 each for four with one dead, 24 for one
  **(verified)**. Dead members get 0; petrified ones get their share **(code)**. Members left in town get nothing.
- No correction for level differences **(code)**. Level 70 and 999,999 EXP are the limits; several levels in one fight are possible.
- A level gives 1 skill point.

**Finds**
- Each enemy leaves at most one item; at most 8 items per fight, kills are counted up to 30 **(code)**.
- The slots are rolled from the last to the first and the first hit ends it: conditional drop, drop 2 (rarer), drop 1. So
  drop 1 is really lower than its number: a Treerat gives Soft Hide in 25 percent, Small Fang in 45 percent of the rest =
  34, nothing in 41. With both set to 100 percent only Soft Hide came **(verified)**.
- Chance = listed percent x LUC factor x Scavenge (110 to 130 percent, several owners multiply). LUC factor = (party LUC
  sum + 2000) / (party level sum / 5 + 2000): 50 LUC each is about +10 percent, relative. Dead members count **(code)**.
- Conditional drops (23 enemies, 14 of them about the damage type of the killing blow): see
  `drop3_condition` in `data/enemies.csv`. Kinds: killed by or not by a damage type, killed within a number of rounds,
  killed by instant death, head, arms and legs all bound at death. Two of them tried, round 1 met and physical kill
  refused **(verified)**.
- If the bag is full, the player picks what to leave (systems.md, Full bag).
