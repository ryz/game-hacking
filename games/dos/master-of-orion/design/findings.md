# Master of Orion - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## Copy-protection question accepts any answer (at least for a while)
**Behavior:** the "Identify this class of ship" question (manual pages 59-64, eight class names) appeared two turns after a Continue (`extra_copy_protection`); each of the eight answers returned to the main screen and two more turns played normally.
**Intended:** a wrong answer should be punished (README.TXT: the Continue file is deleted), probably later or on quit.
**Confidence:** (verified) for the two turns; the later effect is not known.
**Impact:** a player without the reference card is not stopped at once.

## Votes shown as "no votes" until the player votes
**Behavior:** in the High Council the player's tally reads "no votes ryz" while the rivals vote and changes to "7 votes ryz" only after the player's choice (`system_council_choice`, `system_council_no_majority`).
**Intended:** the player's own votes are cast last.
**Confidence:** (verified)
**Impact:** none; the "Your choice (7 votes)" line gives the number.
