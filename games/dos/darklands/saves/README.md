# Darklands - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | New World party ryz/Gunther/Hans/Ebhard (ryz: Nobility, Recruit, age 20), saved on the travel map just outside Schleswig, day 1 | `TITLE,settle,NEWGAME,PAGE,PAGE,PAGE,PAGE,PAGE,down:20,w40,enter:20,w200,settle,kp4:30,w100,settle,alt+s,w200,settle,enter,w300,settle` | `766355c30dbf` | 2026-11-30 |
