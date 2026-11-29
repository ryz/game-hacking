# Eye of the Beholder - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | New party RYZ (fighter), CONDI (paladin), EBO (dwarf fighter/cleric), CUBI (elf mage) at the start of level 1 (Upper Sewer Level), spells memorized and rested, saved from Camp > Game Options > Save Game | `pow,TITLE,down,enter,w300,settle,PARTY,p,w300,settle,c,w60,CLICK:60:41,w60,CLICK:60:61,w30,CLICK:60:61,w30,settle,CLICK:150:131,w60,CLICK:60:58,w60,settle,CLICK:200:75,w60,settle,CLICK:60:53,w30,CLICK:60:61,w30,CLICK:150:131,w60,settle,CLICK:60:24,w60,settle,w120,settle,CLICK:60:110,w60,CLICK:60:41,w60,settle,CLICK:30:63,w120,settle,CLICK:150:127,w60,CLICK:150:127,w60,settle` | `f2c1a68e07cf` | 2026-11-29 |
