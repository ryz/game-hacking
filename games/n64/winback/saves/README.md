# WIN BACK - saves

Made by the agents while playing (owner's rule 2026-11-15: committed so the owner can jump in). `.sav` = the core's save memory, 296,960 bytes: EEPROM (2 KiB), four Controller Paks (32 KiB each), SRAM (32 KiB), FlashRAM (128 KiB), in that order. Rename it to the game's `.srm` for RetroArch's Mupen64Plus-Next core; other emulators want the part the game uses as its own file (.eep, .mpk, .sra, .fla). `.state` = Mupen64Plus-Next libretro core savestate of the exact moment (that emulator only). In routes: `sav:NAME` prefix (power on with that save).

| Save | Files | What it contains | Route at export | SHA-1 (.sav) | Date |
|---|---|---|---|---|---|
| 00_note | `00_note.sav` | Controller Pak with WinBack's own note as the game creates it when Start is pressed on the title (no game saved yet); used as the sav: prefix of every checkpoint after the title, see playbook Emulation notes | `pow,TITLE,start,w180` | `ca333b76a2e6` | 2026-12-08 |
| 01_unlocked | `01_unlocked.sav` | System data only (no story progress): Trial mode (stage select), Max Power, Sudden Death and all 20 versus characters unlocked with the game's own button codes, then OPTION > CONTROLLER PAK > SAVE to Pak 1; options at defaults (Story mode NORMAL) | `sav:00_note,TITLE,CODE_TRIAL,w150,b,w60,CODE_CHARS,w150,b,w60,CODE_MAXPOWER,w150,b,w60,CODE_SUDDEN,w150,down,down,a,w150,down*4,a,w120,down,a,w120,a,w180` | `4cce6f93872e` | 2026-12-08 |
