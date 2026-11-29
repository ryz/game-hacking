# Populous - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | Genesis (Conquest world 0) at first control, deity ryz: RYZ01.GAM in POPULOUS/POPULOUS (Game Setup > Load a Game) | `pow,TITLE,settle,CONQUEST,STARTGAME,w120,g,w60,CLICK:196:500,w30,CLICK:110:732,w90,tab,w20,type:ryz01\n,w90,CLICK:300:652,w30,type:ryz01,w30,CLICK:224:732,w120` | `d9b72403048a` | 2026-11-29 |
| 02_genesis_settlements | `02_genesis_settlements.sav` | RYZ02.GAM: Genesis played honestly about 2.5 minutes, three Good settlements (start set shot 18) | `pow,TITLE,settle,CONQUEST,STARTGAME,w120,CLICK:340:640,w20,CLICK:360:600,w20,CLICK:380:560,w20,CLICK:420:600,w20,w60,w1800,f8,w30,CLICK:440:680,w20,CLICK:470:720,w20,CLICK:410:720,w20,w60,w7200,f8,w30,SAVEGAME:ryz02,w60,!` | `3c3fd751c72a` | 2026-11-29 |
