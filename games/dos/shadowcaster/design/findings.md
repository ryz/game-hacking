# ShadowCaster - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## A part change quits the program
**Behavior:** stepping on the black sparkling floor in the alcove behind the Garden Ruins courtyard door shows
the Raven logo and ends RAVEN.EXE; the CD's SHADOW.BAT loop then plays a cutscene (`ADPLAY read`) and starts
`RAVEN restart`, which continues in part two of the level (shots `env_teleporter_pad`, `cutscene_ruins`,
`gameplay_ruins2_arrival`; checkpoint `ruins2`). With RAVEN started on its own, without SHADOW.BAT, the player
lands at the DOS prompt (GOG's `run.bat` calls SHADOW.BAT, so it is fine there).
**Intended:** yes: the CD version plays its rendered cutscenes from a separate program between parts.
**Confidence:** (verified)
**Impact:** anyone starting RAVEN.EXE directly (a hand-made shortcut, a front end) loses the game at the first
part change unless they type `raven restart`.

## Abilities that cost Power with nothing to show
**Behavior:** in the open courtyard, Caun's F6 and Kahpa's F6 each took 6 Power and Grost's F5 took 25 with no
visible effect (RAM, preview `ab`).
**Intended:** likely: healing at full Life, a sonic attack with no target, a wall punch with no wall still
charge their cost.
**Confidence:** (RAM) for the costs, (inferred) for the reason.
**Impact:** a new player testing abilities in the open burns a third of a Power pool on Grost alone.

## Turning speeds up while a key is held
**Behavior:** holding left for 30 frames turns 45 degrees, 60 frames about 90, 120 frames clearly more than 180
(the compass ends on NW after a "half turn" from S).
**Intended:** yes (turn acceleration, as in Wolfenstein 3D).
**Confidence:** (verified)
**Impact:** none for players; for routes use repeated short turns.
