# Populous (DOS) - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Flood and Armageddon cannot fire below half the manna range
**Behavior:** manna is kept as a number from 0 to 65535. Flood (`f`) did nothing at 32700 manna and fired at
60000, leaving 20008: it costs about 40000. Armageddon needs more still (it fired at 65000).
**Intended:** probably: the two last powers sit at the far end of the manna bar.
**Confidence:** (RAM) manna poked and read back; flood verified (`system_flood`).
**Impact:** a player meets these powers only with a very large population; a manna value written as a signed
number (cheat tools) never reaches them.

## Armageddon is off until ticked in Options for Good
**Behavior:** `w` did nothing on Genesis at 65000 manna; after ticking "Can use Armageddon" in Options for Good
(shift+`b`) the same key started it at once (`system_armageddon`). The World to Conquer table has no Armageddon row.
**Intended:** a switch for custom play; the Conquest table does not say it is off.
**Confidence:** (verified).
**Impact:** the strongest power is hidden behind an options screen; with it a player can end any world in one
battle (here the Good side lost that battle: `gameover_armageddon`).

## A flood on Genesis ends the game at once
**Behavior:** on Genesis water is fatal. A flood cast after raising a hill (`@town`) drowned every Good walker
and gave Game Lost within 20 frames (`gameover_flood`); cast at the very start the island kept its walker
(`system_flood`).
**Intended:** yes (manual: water is fatal kills everybody in water).
**Confidence:** (verified).
**Impact:** the player's own flood can lose the world.

## Score 500 on every Genesis table
**Behavior:** Genesis won by the computer playing Good (446 battles, 67 castles), lost by surrender and lost by
flood all showed YOUR SCORE 500; a custom world won showed 148650, an Armageddon loss 5030.
**Intended:** unclear (perhaps a base score for battle 0, or the score counts only the player's own acts).
**Confidence:** (verified) the numbers; (inferred) the reason.
**Impact:** none known; the score may decide the next Conquest world (source).

## Paint Map and Move to Next Map do nothing visible in Conquest
**Behavior:** choosing Paint Map in Game Setup during a Conquest game returns to the same play screen; Move to
Next Map and Restart this Map on Genesis gave the same fresh Genesis picture.
**Intended:** Paint Map is for custom games (manual); next map probably moves only in custom games.
**Confidence:** (verified) in previews, not in the set.
**Impact:** none.
