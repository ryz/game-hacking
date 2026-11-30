# Star Control II - findings: quirks, exploits and likely bugs

Each entry: what the game does, what was probably intended, how sure we are, and what it means for a player.

<!-- Template:
## Short name of the quirk
**Behavior:** what happens, how to reproduce (route/checkpoint, shot id).
**Intended:** what the designers most likely meant, or "unclear".
**Confidence:** (verified) / (source) / (RAM) / (inferred).
**Impact:** what it changes for a player (exploit, softlock, balance).
-->

## The Ilwrath attack after the moon base is lethal to the starting Nomad
**Behavior:** after the lander report on the moon base and the next talk with Hayes ("We found the base, but
it was abandoned years ago"), an Ilwrath Avenger jams Hayes' signal, hails ("And Now, YOU DIE!") and attacks at
Earth. Left alone, the Nomad goes from 51 crew to 0 in about 360 frames and the game returns to the title
menu about 840 frames after the fight starts (`ilwrath_flame`, `nomad_destroyed`; checkpoint `ilwrath_combat`).
The Nomad's single ion-bolt gun fires from the nose with `/`.
**Intended:** a first combat lesson; the player is expected to keep out of flamethrower range and shoot.
**Confidence:** (verified) for the attack and the loss; (inferred) for the intent.
**Impact:** a new player who does not know the combat keys loses the game minutes after the tutorial.

## The moon base energy signature must be touched exactly
**Behavior:** the energy scan of Luna shows one dot; a landing a few pixels away and driving north passes it
by (the scout's run). Landing with the cross on the dot and turning to the base reaches it, and a four-page
REPORT FROM SURFACE follows ("we have discovered an alien base ... abandoned many years ago ... robotic
construction vehicles ... hyperwave locked in transmit mode ... we will scavenge as much as we can"); the
lander then lifts off by itself (`moon_report`, checkpoint `moon_report`).
**Intended:** yes.
**Confidence:** (verified).
**Impact:** the base is small on the map; players may miss it as the scout did.

## No game-over screen
**Behavior:** when the flagship is destroyed the game cuts back to the Start New Game / Load Saved Game / Quit
Game menu without a message (`nomad_destroyed`).
**Intended:** likely.
**Confidence:** (verified).
**Impact:** an unsaved session is simply gone.
