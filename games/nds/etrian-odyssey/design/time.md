# Etrian Odyssey - time

How the clock runs and what depends on it. Marks: **(verified)** tried in play, with the clock set in memory;
**(code)** read in the program; **(data)** read in the game's tables.

## The clock
- In-game time only, no link to the real clock. It starts at 10 am on day 0. The screen shows the full hour (12 am and 12 pm as 00).
- **One step to another square = 2 minutes** **(verified)**: 30 steps an hour, 720 steps a day.
- Nothing else moves it in the Labyrinth: turning, waiting, menus and fights take no time **(verified)**.
- In town only the inn moves it: Sleep to the next 5 am, Nap to the next 6 pm **(verified)**. Sleep at 5 am takes a full day.
- Four periods **(code)**; the disc beside the hour shows them.

| Period | Hours | Used for |
|---|---|---|
| Morning | 5-9 | one quest F.O.E. |
| Day | 10-15 | three F.O.E.s |
| Evening | 16-17 | two of the same three |
| Night | 18-4 | night look, Nap closed, Sight, seven quest F.O.E.s |

## What midnight does
A new day starts when the clock passes 0:00, walking or asleep **(verified)**. Sleeping between 0 and 5 am starts none **(verified)**.
- **Gathering is refilled.** Chop, Mine and Take have a number of uses per day, the sum of the party's skill at most 99; the
  three counters of used ones go to 0 **(verified)** counters, **(code)** meaning.
- **F.O.E.s and bosses come back.** A beaten one gets a number of days that drops by 1 at midnight **(verified)**; at 0 it may
  appear again **(code)**. Mostly 7 days for F.O.E.s, 14 for bosses and the big ones, 2 or 3 for a few; `respawn_days` in
  `data/foes.csv` **(data)**. Those with 0 are mostly tied to quests and story.
- Seven nights at the inn are a week: with a party at level 30 that is 360 en a night, without a step in the Labyrinth.

## What the time of day does
- **Look:** the plaza has a day and a night picture, B1F turns dark at 6 pm and bright at 5 am **(verified)**. Of the Labyrinth only the
  first stratum has a night look **(code)**.
- **F.O.E.s with hours** **(data)**:

| F.O.E. | Floor | Hours |
|---|---|---|
| Clover | B1F | 5-10, needs a quest or event |
| Assassin (two) | B10F | 10-18 |
| Petaloid | B6F | 10-16, needs a quest or event |
| Nightoad (four), Hextoad (three) | B18F | 18-5, needs a quest or event |

- **Events:** 4 of 386 event squares have hours: three at B1F (19,21), for 18-24, 0-4 and 5-17, one at B2F (1,9), 5-17 **(data)**.
- **Skill:** the Ronin's Sight raises attack damage at night or when blinded **(code)**.
- **Inn:** Nap is grey at night **(verified)**.

## What it does not do
Random encounters, enemy stats, how F.O.E.s move, shop stock, prices and opening hours do not ask the clock **(code)**: none
of the 20 places that read the period belongs to them. No deadline was found; only the Guild's trial asks for five days on B8F
(quest text), which is 3,600 steps.
