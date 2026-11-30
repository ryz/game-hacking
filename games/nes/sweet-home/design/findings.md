# sweet-home - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## The zombie does not die at zero hit points
**Behavior:** in a forced battle against the zombie (ゾンビ) with its hit points set to 0 or 1, Asuka's 1-point
blow brings them to 0 or below and the message says the damage was dealt, but the zombie stays and fights on;
the same recipe ends a battle against maggots at once (`battle_win`). Route: playbook "Read first", Forced battle.
**Intended:** unclear; the zombie may need a particular weapon or tool, or regain strength.
**Confidence:** (RAM) for the values, (verified) for the screens; the cause is (inferred).
**Impact:** none for normal play known; a recipe for "win" screens must use another enemy.

## Battle HP column is not redrawn when hit points change outside a round
**Behavior:** after Asuka's HP was lowered in memory the battle's HP column kept showing 100 until a round
ended (`battle_enemy_attack` route family, playbook Death).
**Intended:** the column is drawn once per round.
**Confidence:** (RAM).
**Impact:** none in play.

## Members put on a non-floor square scream for help
**Behavior:** a member placed by memory on a wall or void square shows "きゃー!! たすけてー!" (kyaa! help!) at once.
**Intended:** probably the game's fall or trap message, reused when the square under the member is not floor.
**Confidence:** (inferred).
**Impact:** only for warps; pick floor squares.
