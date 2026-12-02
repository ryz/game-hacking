# Questron - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = a ZIP of the disk images the game has written to (whole images, same names as in the game's ZIP): unzip it and use those images in place of the originals in any Apple II emulator. `.state` = AppleWin libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 01_start | `rom/saves/apple2/questron/01_start.sav` (not committed) | RYZ the serf, just created: overworld by Geraldtown, HP 200, food 90, gold 57, rawhide (saved with END on disk 1) | `pow,MENU,settle,3,w300,1,w300,type:RYZ\n,w2400,settle,space,w900,space,w900,space,w900,space,w900,disk:2,esc,w900,settle,e,w300,settle,disk:1,esc,w900,settle,disk:2,esc,w300,settle` | `a6aa637de276` | 2026-12-02 |
