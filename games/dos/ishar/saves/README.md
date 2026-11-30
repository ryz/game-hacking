# Ishar: Legend of the Fortress - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 02_angarahn_party2 | `02_angarahn_party2.sav` | Aramir and Kyrian outside the Angarahn tavern after the first fight; in-game save RYZ.SAV (load: keypad 9, Load previous saved game, type ryz) | `TITLE,settle,space,w300,kp1,w300,settle,kp3,w20,kp8*25,w30,kp1,w20,kp8*2,w30,settle,kp6*3,w10,f2,w30,f2,w30,f2,w30,f2,w30,f2,w30,f2,w30,f2,w30,f2,w30,settle,kp8*4,w30,kp4,w30,kp8,w100,settle,CLICK:280:131,w150,CLICK:30:30,w150,settle,CLICK:127:133,w200,settle,CLICK:127:133,w200,settle,CLICK:300:131,w100,settle,CLICK:285:110,w200,settle,SAVE:ryz,settle` | `9b58144d2339` | 2026-11-30 |
| 01_start | `01_start.sav` | Aramir alone at the start (Fragonir meadow, 1000 gold left after the fee); in-game save RYZ.SAV | `TITLE,settle,space,w300,kp1,w300,settle,SAVE:ryz,settle` | `99b192b2012a` | 2026-11-30 |
