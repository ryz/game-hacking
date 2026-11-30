# little-samson - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Two Normal passwords lead to each other's stage
**Behavior:** the password table row for stage 0A (3MTT) starts stage 0C, and the row for 0C (FWWF) starts 0A
(checkpoints `pw0a`, `pw0c`; shots `env_l0a`, `env_l0c`).
**Intended:** unclear; the table may simply be ordered differently from the stage numbers.
**Confidence:** (verified) for the stages reached; the table order is (RAM / code reading by the scout).
**Impact:** none for a player who copies the password the game shows.

## A hero can die through held life
**Behavior:** with every life value held full by a cheat, the winged boss's beast form (level 1A) still took a
life from Samson when his life was held at 8 of 20; holding it at 20 kept him alive.
**Intended:** unclear: the beast's charge probably does more than 8 points in one hit.
**Confidence:** (RAM)
**Impact:** none in normal play; for capture routes hold each bar at its maximum.
