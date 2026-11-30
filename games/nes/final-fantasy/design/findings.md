# final-fantasy - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Attacks on a monster already killed are wasted
**Behavior:** when several members target the same monster and it dies, the later attacks show "Ineffective"
instead of moving to another monster (start set `31_hit` round; main `battle_2hits` route, rounds before it).
**Intended:** unclear; later remakes retarget automatically.
**Confidence:** (verified)
**Impact:** a new player loses whole turns by letting every member attack the first monster; spread the targets.

## Level-up not triggered by poked experience
**Behavior:** raising a member's EXP total in memory to 8 points below the next level and winning a 12-EXP fight
showed no level-up message, and the EXP total read back unchanged after the fight.
**Intended:** the battle seems to work on a copy of the member data written back elsewhere.
**Confidence:** (RAM)
**Impact:** cataloguing only: a level-up screen needs a real fight chain or another poke.
