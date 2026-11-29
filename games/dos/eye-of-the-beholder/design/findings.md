# eye-of-the-beholder - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Turn undead without a command
**Behavior:** on level 2, as zombies came into view, the message "EBO uses the power to turn undead!" appeared
although no key or click was given (`battle_zombie`, `battle_zombies_two`; route: `@l2` warp, pointer parked,
wait). It was not seen with the armoured skeletons behind the button door.
**Intended:** unclear; the rulebook describes turning as a cleric action with the holy symbol.
**Confidence:** (verified) for the message; the cause is (inferred).
**Impact:** a cleric in the party may act against undead on its own.

## The level-1 ladder does not move a warped party
**Behavior:** stepping from (1,4) onto the ladder square (1,5) of level 1 after a position warp leaves the party
on level 1 facing a wall; clicking the ladder does nothing (`env_l1_ladder`, playbook Open questions).
**Intended:** the ladder leads to level 2 (cluebook loc 19).
**Confidence:** (verified) for what happened; whether the warp or an unsolved puzzle blocks it is unknown.
**Impact:** none for normal play; level 2 is reached through a save made by `tools/mksave.py`.

## Experience for a shared kill
**Behavior:** CUBI's Magic Missile killed the first kobold; RYZ's experience went from 7996 to 7999 (poked
start value), enough with 7998 for "RYZ has gained a level of experience." (`system_levelup`,
`inventory_levelup`: 8001, fighter level 4).
**Intended:** experience is shared by the party (AD&D).
**Confidence:** (RAM)
**Impact:** every character gains from every kill.
