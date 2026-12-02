# The Legend of Zelda: A Link to the Past - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Leaving a warped-into Dark World interior lands on the Pyramid
**Behavior:** after entering a Dark World house by the entrance warp (`WARP:NN` from `@dw`) and walking out,
ryz stands on top of the Pyramid, not outside that house; Light World houses (entered from `@mid_out`) mostly
return to Link's house, a few (Kakariko elder's house, the Death Mountain caves, the Lost Woods lair) to their own door.
**Intended:** unclear: the exit position comes from where the game last stored the overworld position, which
a warp does not update (inferred).
**Confidence:** (verified) with routes in `work/plan` preview int.txt (capture 2026-12-02); cause (inferred).
**Impact:** none for a player (no warps in normal play); capture agents must enter the door honestly or pick
entrances whose exit is their own door.

## The game over menu after a fire-bar death in Skull Woods
**Behavior:** entering Skull Woods by its boss-lair door with the mid-game kit and walking up, the fire bars
burn ryz from 6.5 hearts to zero within the route (`gameover_menu`).
**Intended:** yes, a hazard.
**Confidence:** (verified)
**Impact:** the lair corridor is a strong damage trap.
