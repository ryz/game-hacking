---
skill: game-capture
---

# Open lessons - game-capture

Read this before working: lessons from single runs that are not in `skill.md` yet. A lesson that a second run
confirms, or that the owner states as a rule, is promoted into `skill.md` (or the document it names) and
removed here. Every run's full feedback, newest first: `feedback-log.md` (history, not required reading).
Tool wishes are not listed here: `docs/backlog.md`.

- **Position searches:** add a wait-only control step (the value stays while waiting) and trust an address only
  after a poke changes the picture; walking-vs-walking scans find timers and copies (ShadowCaster DOS, 2026-12-01).
- **Simulation and strategy games:** look for the game's own computer-plays-both-sides or demo mode and its
  speed key before playing a world by hand: developed and won states in a few waits (Populous DOS, 2026-11-29).
- **A poked value that "does nothing":** try it above 32767 / 127 (signed vs unsigned) and read the options
  screens' switches before calling a feature gated (Populous DOS, 2026-11-29: flood, Armageddon).
- **3D games, creatures:** read the room files' creature records too, warp into every creature room in one
  survey preview; a creature missing after a warp is story-gated: box the flag hunt (Resident Evil PS1 r2,
  2026-11-29).
- **Helpers copied from another game** (nav, warp): measure first (one `left:20`, read the angle) before
  trusting signs and rates (Resident Evil 3 PS1, 2026-11-29).
- **Real-time enemies:** find the actor pool by diffing two DRAM dumps a few frames apart (moving x/y pairs),
  then the allocator; identify records by handler/kind, not a state field. Endings: follow the ending text to
  the code that sets the win flag (Alien vs Predator round 2, 2026-11-28).
- **`preview.py --crop` takes native coordinates**, not sheet coordinates (Alien vs Predator, 2026-11-28).
- **Party games: do not poke the facing byte.** Move by position pokes plus the game's own turns; a poked
  facing left the champions' formation unrotated and no blow landed (Dungeon Master, 2026-11-20, ~15 calls).
- **Clean warps and forced battles:** find the game's main state byte and write its "enter map" / "start
  battle" values instead of poking position alone (Phantasy Star, 2026-11-19).
- **Fixed encounters may be set up only on floor entry:** warp onto stairs, an elevator or a chute, not next
  to the room (Wizardry I NES, 2026-11-18).
- **Special squares:** one route per open side, taken from the decoded walls (Wizardry I DOS, 2026-11-19).
- **Item powers can hide behind Equip as well as Use:** read the item records before calling a quest item
  inert (Wizardry III DOS, 2026-11-19).
- **Check the must-have list** (title, menu, first control, HUD, game over: `docs/capture-guide.md`) before
  the first full verify, not after (Ultima II, 2026-11-19).
- **Shots added during a run:** `shoot.py SLUG SET --verify --only id,id` checks just those (Shin Megami
  Tensei run 2, 2026-11-17).
- **Scripts that play routes** use `emu.start(game, route)` and `emu.play(emu, game, rest)`; a hand-made token
  list needs `emu.expand(game, emu.split(...))` for macros (Dungeon Master, 2026-11-20). Prefer
  `tools/preview.py` to a script of your own.
- **Townspeople to talk to:** find the NPC object table (position, line pointer) and the collision grid early and
  plan a Talk route per person; trying waits against wandering people fails (Sword of Vermilion, 2026-11-20).
- **Menu-driven warps (Aries-style lists):** check the destination by its RAM index, not by the keys sent
  (Sword of Vermilion, 2026-11-20: three checkpoints reached the wrong towns).
- **Restyles that must not change routes** (palette, font, display option): copy the published PNGs before the
  retake and compare each retake with its old picture through a colour map (Beyond Zork palette 6, 2026-11-21).
- **Walks without random fights:** search a fight-free wait per step (check a fight indicator after each step)
  instead of previewing whole routes (Bard's Tale III Apple II, 2026-11-21: `tools/safewalk.py`).
- **A first-person view that stays black after entering** may be darkness, not a load hang: click once or
  light a torch/spell before waiting longer (Dragonflight, 2026-11-22).
- **A boss whose health does not move after visible hits:** stop after two variants; find where the projectile
  stopped and what map lines are there (Doom E2M8: the firing spot was inside a solid column), not more ammunition
  (Doom, 2026-11-25).
- **Death or end frames of a boss:** put `?` after every token of its last rounds in one preview instead of guessing
  fixed waits (Doom 1.1, 2026-11-25).
- **Finding monsters in real-time games:** generate warp lines for candidate squares and preview them cropped to the
  view with two `?` frames per spot (`w600 ?,w600,!`); one sheet surveys a level (Eye of the Beholder, 2026-11-29).
- **Platformer start sets:** a greedy honest search over token groups scored by scroll position (own state file per
  run), previewed with `?` marks every few groups, plays a stage without looking (Little Samson, 2026-11-30: `games/nes/little-samson/tools/bot.py`).
- **Party games with separated members:** poke another member's room and position while the game waits in a menu,
  then switch to them: the game redraws the room itself (Sweet Home, 2026-11-30). Pokes made before a menu opens
  can be written back when it opens.
- **Menus that drop presses:** when a `play.py` screen disagrees with the keys sent, replay the keys with `emu.py --seq`
  before retrying; write menu keys as `key,w40` (Final Fantasy NES, 2026-11-30, ~45 calls).
- **Real-time brawlers:** a bot that reads player and enemy positions from RAM and prints the tokens it pressed turns
  fights into routes (River City Ransom, 2026-11-30: `tools/fightbot.py`); spend leftover budget on the action shots.
- **Bosses that never appear:** decode the area's spawn script and its condition table before more bot runs; a table that
  looks like "skip if beaten" may be "needs these beaten": set all progress bits once (River City Ransom, 2026-11-30).
- **Tactics and menu-cursor games:** find the map cursor RAM first and build unit moves by tracking it (a helper like
  `games/nes/fire-emblem/tools/turn.py`), not by list jumps or counted presses (Fire Emblem NES, 2026-11-30, ~60 calls).
- **Encounters that seem tied to time:** scan the step count first: some games roll per step, not per frame
  (Questron II DOS, 2026-11-30).
- **Town or menu pointers not drawn on settled frames:** watch money/inventory RAM on every menu route; one extra
  key after a message can act on the next line (MechWarrior DOS, 2026-11-30: an extra `down` sold a mech).
- **3D examine prompts:** stand on the event's trigger point itself (from the map's event data), not merely
  near the object: cross does nothing a step away (Silent Hill PS1, 2026-12-02, ~4 calls).
- **Top-down room games:** warp into every room once, montage the frames and scan for door/cave tiles before
  routing caves or shops (Legend of Zelda NES, 2026-12-02: 128 rooms, all caves in three calls).
- **3D stage with no walkthrough reachable:** cap honest exit-finding at about 30 calls; first find the
  stage-clear call in code (the results screen's text or the stage number variable, `--xref`) and read what
  triggers it (WinBack N64, 2026-12-08: about 60 calls on stage 1's exit, not found).
- **A trick that produces one story-only screen** (stage clear, save prompt): try it on the last stage at once
  (WinBack N64, 2026-12-08: it gave both final fights' scenes and the last stage's clear, though not the ending).
- **Do not call a scene an ending** until the frames after it show credits or a return to the title: watch on
  with `?` marks first (WinBack N64, 2026-12-08: the reported "ending" was the first of two fights in the stage).
- **Action shots in a 3D game:** first find what the camera does in each state (in cover, aiming, firing) with
  one route marked every frame or two, then pick frames; the first 20 or so frames after a state change often
  hold the only front or profile view (WinBack N64, 2026-12-09).
- **A game's signature action** (here: cover, lean, fire) needs its own readable shots: the pose from the front
  or side, the enemy visible, two environments, the muzzle-flash frame, and a `seq-` set of the steps; several
  shots from one spot and one camera read as one picture. Owner's request 2026-12-09 after the first WinBack
  set ("we need some better shots in cover, leaning out of it and shooting"); the general wording is the
  coordinator's reading.
- **Menus with one-time help or unlock boxes:** play the first visit one screen at a time and batch only sequences
  already seen: a surprise box shifts every later key (Etrian Odyssey NDS, 2026-12-29, about ten rounds).
