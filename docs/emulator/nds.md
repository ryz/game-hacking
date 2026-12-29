# Nintendo DS

Platform notes for `nds` games (Nintendo DS cartridges). The general rules (routes, tokens, the working loop) are
in [README.md](README.md). Added 2026-12-29 and checked with the test cartridge `tests/make_nds_rom.py` (tests
`test_nds_*`) and one commercial game, Etrian Odyssey (start to the first save, warps to floors of all six strata).

## Backend
melonDS 0.9.3 as a libretro core (`libretro/melonDS`, pinned commit), run inside the Python process by
`tools/lrcore.py`. Built by `sh tools/setup_emu.sh nds` (about 20 s) into `tools/melonds/`, without OpenGL and
without the recompiler: the software renderer (native resolution, no upscaling) and the interpreter.

No BIOS or firmware file is needed: the core's built-in free BIOS and a generated firmware (user name, language)
are used, and the cartridge is started directly, without the console's menu. A game that depends on the real
BIOS could behave differently; none is known here.

`tools/melonds-debug.patch` changes the core:
- **Savestates hold the whole machine.** The core left out state that later frames depend on (the finished 3D
  picture and its polygon list, processor pipeline and timing fields, the divider, sprite lines, decryption
  tables, firmware contents, touch and microphone), stored polygon vertices under wrong numbers, and kept the
  shared work RAM mapping of the time before the load. A loaded state now continues byte for byte like the run
  that made it, also in a fresh process (tests; and in Etrian Odyssey at four points: ten frames and the whole
  11.7 MB state compared).
- **Power-on is defined.** Memory and fields that were never initialised start as zero.
- **The clock follows the driver** (`retro_gamedb_set_time`): 2000-01-01 00:00 UTC at power-on, one frame's time
  per frame, kept in the savestate.
- No sockets, no save files written next to the ROM, nothing on stdout; the save chip is exposed as
  `RETRO_MEMORY_SAVE_RAM`.
- `retro_gamedb_input` (buttons, stylus, lid, microphone), `retro_gamedb_read`, `_poke`, `_pc`.

Speed: about 400 frames per second on simple screens, about 165 with 3D (59.8 is real time).

## Models
`ds`, or `ds-LANG` with the language set in the console (`jp fr de it es`; plain `ds` is English). Games with
several languages follow it. Not supported: DSi mode and DSi-only games, the GBA slot, wireless and Wi-Fi play.

## Games
A game is one `.nds` cartridge dump. `intake.py` checks the header's checksum and takes the title from the banner
(what the console's menu shows); region from the last letter of the game code (`E` North America, `J` Japan,
`P` and others Europe). The header does not say how a game saves: the core looks the game code up in its list,
and gives an unknown game an 8 KiB EEPROM.

## Screenshots
256x384: the upper screen above the lower (touch) screen, without the gap of the real hinge. A line that crosses
both screens is therefore closer together than on the console. Full brightness is 251, not 255 (the console's
6-bit colour). When a game turns a screen off, that half is black. Both halves are always in the shot.

## Buttons and stylus
`a b x y l r start select up down left right`; `lid` held = lid closed, `mic` held = blowing into the microphone
(noise). The stylus, in pixels of the **lower** screen (0-255, 0-191; subtract 192 from a y read off a screenshot):

| Token | Effect |
|---|---|
| `touch:X:Y` | tap, like a button (press.hold, then press.wait) |
| `touch:X:Y:N` | held N frames, no wait |
| `drag:X1:Y1:X2:Y2[:N]` | a straight line in N frames (default 20, then press.wait), then lifted |

Buttons cannot be held during a stylus token.

## Memory
ARM9 addresses, eight hex digits (`poke:02100000=08`); values are little-endian.
- `02000000-023FFFFF` main RAM (mirrored up to `02FFFFFF`). `find` covers all of it.
- `03000000-` shared work RAM as mapped to the ARM9; `03800000-0380FFFF` the ARM7's own RAM; the ARM9's fast
  memories (TCM) where the game put them; `05000000-` palettes; `07000000-` OAM.
- Read only: `06000000-` video memory as mapped, `06800000-068A3FFF` the banks A to I one after the other,
  `FFFF0000` the BIOS. An unmapped address is an error; hardware registers are not peeked.
- A poke into code takes effect at once. `regs` gives the ARM9's next instruction.

## Cheats
Action Replay DS constant writes: `gs:02100020 12345678` (32 bit), `gs:12100020 00001234` (16), `gs:22100020 000000FF`
(8), written every frame. Conditions, pointers, loops and the `D` codes are refused: use `freeze:ADDR=HEX`.

## Saves
The battery save is the cartridge's save chip as it is. `play.py export` writes it as `.sav`; melonDS and most
emulators and flash cards take it as `<rom name>.sav`. `sav:NAME` powers on with it; a file of another size is
refused. The export is refused while the chip is as at power-on (nothing saved). Checked with
Etrian Odyssey (64 KiB chip): saved at the inn, exported, loaded through the game's own Load Game.

## Working notes
- **Files on the cartridge.** DS games keep their data as files with names: list them first
  (`games/nds/etrian-odyssey/tools/rom.py`, usable for any cartridge: file system and LZ10 unpacking). Tables found
  there can be searched in main RAM, which gives the addresses for warps and pokes without a RAM search.
- **3D views never settle:** `settle` runs to its limit (300 frames). Use fixed waits and `!` at the end of routes.
- **Long chains are slow to rebuild** (about 165 to 400 frames per second): put a checkpoint every few hundred
  frames, and give `cachecheck.py --flat leaves` and a full `shoot.py` some minutes in the background.
