# Etrian Odyssey - party and roster

Who belongs to the guild, who goes out, and where to change it. Marks: **(verified)** tried in play, some with members, HP or
conditions set in memory; **(code)** read in the program; **(text)** only the game's wording.

## Two levels
| | Guild roster | Party |
|---|---|---|
| Size | up to 16; with 16, Register answers "roster is full!" **(verified)** | 1 to 5 in two rows of three places **(verified)** |
| Changed in | Explorers Guild: Register, Organize | members: Explorers Guild, Formation; places only: Y, Party |

Nobody is fixed: the first adventurer can be dismissed like any other **(verified)**. With nobody in the party, every place in
town except the guild is grey **(verified)**.

## Add a member (guild, Register)
- Name (touch keyboard), class, one of four portraits, YES. Free of charge, the same name and class may be used again **(verified)**.
- The recruit is level 1 with 0 EXP, 3 skill points, no skills, Knife and Tweed (Survivalist) **(verified)**. There is no catching
  up to the party's level; the only better recruits come from Retire ([town.md](town.md)).
- The recruit is on the roster only; Formation puts them into the party **(verified)**.
- Seven classes at the start, two grey **(verified)**. A woman on B11F hands over the Old Scroll (Ronin), one on B16F the Hex Bell
  (Hexer); missed ones are handed over on B21F; the Guildmaster then announces the class **(text)**, floors by the order of the
  event files. The item in the bag alone does not open the class at Register **(verified)**.

## Change who goes (guild, Formation)
- The screen starts empty each time: pick a member left, a place right, repeat, Confirm. To swap one member all are placed
  again **(verified)**. B on the way leaves the old party as it was **(verified)**.
- One member is enough for Confirm; after the fifth the cursor jumps to it **(verified)**.
- Dead or petrified members cannot be chosen: refused at Confirm **(verified)** dead. The apothecary revives them first.
- Y on a name shows that member's status and skills, members outside the party too, without changing anything **(verified)**.

## Change the rows (Y, Party; town and Labyrinth)
- Same screen with the present party only, and Confirm stays grey until all of them are placed: nobody can be added or left
  behind **(verified)**. Free, takes no time. Dead members can be moved here **(verified)**.
- Not in a fight: there only the skill effects and the automatic swap move rows ([combat.md](combat.md), "Rows").
- After that automatic swap the party stays swapped; the game's own help asks the player to set it again **(text)**.

## What the game does with the places
- Nobody in front: a warning, then the back row becomes the front row **(verified)**.
- Gaps in a row are closed to the left **(verified)**, so only row and order count, not the column.
- The order (front left to right, then back) is the order of commands. The fifth sleeps free at the inn ([town.md](town.md)).

## Members outside the party
- No EXP ([combat.md](combat.md), "Rewards") and no healing at the inn: a benched member with 3 HP still had 3 after Sleep, the
  party was full **(verified)**. To heal one, take them into the party first.
- They keep level, skills and worn equipment. The Y menu works on the party bar, so equipment and skill points need a place in the party.

## Remove a member (guild, Organize)
- Leave: two questions, then gone for good, from the party too **(verified)**. Worn equipment is lost **(text)**: take it off first.
- Rest and Retire, from level 30: [town.md](town.md), "Explorers Guild".
- Dead or petrified members cannot be dismissed or retired **(text)**.

## Design notes
- A reserve is costly by design: no shared EXP, no healing, and swapping needs a walk to town. Gathering specialists
  ([gathering.md](gathering.md)) are the use that does not need levels.
- Re-placing all five to exchange one is the weakest part of the interface.
