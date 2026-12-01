# ShadowCaster - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the files the game has written, as a ZIP (DOSBox Pure's save format; folders have their DOS short names): unzip it and copy the files over the ones in your game folder (Might and Magic: `ROSTER.DTA`), or keep it as `<game zip name>.pure.zip` in DOSBox Pure's save folder. `.state` = DOSBox Pure libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `01_start.sav` | Slot 1: Garden Ruins courtyard, Maorin form granted and active, first Boleth killed (score 200) | `TITLE,NEWGAME,f3,w250,PTG:110:40,HITF*10,f3,w30,PTG:110:90,f2,w30,f2,w30,left:20,w10,PTG:265:79,mouse1:10,w30,left:60,up:90,w5,left:6,up:60,w5,PTG:110:80,mouse2:24,w60,down:30,w5,down:30,left:120,w5,f2,w30,PTG:265:79,mouse1:10,w30,PTG:110:90,right:60,up:12,w5,PTG:110:70,mouse2:24,w90,up:10,PTG:110:90,space:24,w90,PTG:238:176,mouse1:20,w300,f1,w30,CLICK:113:121,w30,settle,CLICK:35:38,w30,settle,type:ryz garden ruins maorin,w20,esc,w120,settle,CLICK:139:105,w200,settle` | `edc6836e97da` (the two files BOOT copies, SHADOWCD/HD_CASTR.DAT and SHADOW2.LIB, removed from the ZIP: game data) | 2026-12-01 |
