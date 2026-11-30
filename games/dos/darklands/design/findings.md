# Darklands - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Game over ends the program
**Behavior:** with the whole party dead (`battle_all_dead`) the game shows "Death strikes swiftly" and a tomb scene
(`gameover_death`, `gameover_tomb`), then quits to DOS without returning to the title.
**Intended:** likely (no continue screen).
**Confidence:** (verified) route of `gameover_tomb` plus 300 frames.
**Impact:** the player must restart the program and load a save.

## Click zones below the drawn lines on some pages
**Behavior:** at the Schleswig gate a click on "simply walk out" does nothing; the line answers to the pointer
about 16 pixels lower. On the inn, market and event pages the zones match the lines.
**Intended:** unclear (probably a layout offset on pages whose picture fills the frame).
**Confidence:** (verified) hover survey on `s_gate`.
**Impact:** mouse players must aim below the gate choices.

## Shops: a click does not buy
**Behavior:** at the Goods Merchant clicking an offer only highlights it; P buys the hovered line.
**Intended:** likely (the P command is the purchase).
**Confidence:** (verified) `s_torch`.
**Impact:** none.
