# Star Control II - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | New game in Sol: captain ryz, flagship Nomad, 10 fuel, 50 crew, slot 01 'Sol start' | `NEWGAME,K,space,w40,down,w30,down,w30,enter,w60,K,enter,w200,enter,w60,settle,type:Sol start\n,w200,settle` | `bedcc7fbfa74` | 2026-11-30 |
