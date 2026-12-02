# Questron - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## The ending loops on "INSERT DISK 0" for a character never saved
**Behavior:** after the teleport the game asks for the character disk and saves the character by deleting its
old files first. A character that was never saved with END has no files: the delete fails, the game prints
"I/O ERROR / INSERT DISK 0" and asks again for ever (seen with RYZ played from the start without a save; with
one END save first the credits come up: checkpoint `e_credits`).
**Intended:** the save should overwrite or create the files.
**Confidence:** (verified)
**Impact:** a player who never saved cannot see the credits; the adventure itself is finished.

## The king knights anyone who speaks to him
**Behavior:** the king's audience gives "I KNIGHT THEE SIR RYZ" and +15 stamina to any rank below knight,
also a serf (shot `castle_king`); the program checks only for an attack and for the knight rank.
**Intended:** probably only after Mesron's ranks or the trumpet; unclear.
**Confidence:** (verified) on screen; the rank effect (source: program).
**Impact:** an early shortcut to knighthood and stamina.

## Dice advance only when the game rolls
**Behavior:** the random numbers come from the BASIC generator, which moves only when the program draws one:
waiting does not change the next monster; different actions do (the first fight of the start set comes after
exactly 48 paced steps).
**Intended:** yes (a property of the language).
**Confidence:** (verified)
**Impact:** an encounter can be avoided or provoked by the number of actions, not by time.
