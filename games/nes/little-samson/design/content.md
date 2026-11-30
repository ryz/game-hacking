# Little Samson - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. Read it to see the range of what a player meets. The rules behind the content are in
[systems.md](systems.md), the screens it appears on in [interface.md](interface.md); the same shots appear
there, overlap is intended. Notation: [README.md](README.md). Check: `python3 tools/lenses.py nes/little-samson`.
Shots are named by id (set `main` unless a `start` id is given). Level numbers are the game's internal stage
numbers (hex, as in the playbook); the game itself shows no stage names.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | about 23 stage looks and 12 boss arenas **(verified by warp)** | all stage starts, 12 arenas | ../playbook.md "Game structure" |
| Opponents | stage enemies (not counted), about 14 bosses, several with a second form **(verified)** | 6 stage enemies, 18 boss shots | |
| Items | heart, bell, crystal orb, potion, 1-up **(source)** | heart | |
| Equipment | none | | |
| Abilities | one attack and one movement gift per hero | all eight | systems.md |
| Characters | four heroes, the king, his guards, warlords, a pink-robed figure | all four heroes | |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Snowy mountains, grass ledges | Samson's opening stage | blue sky, snow peaks, stepped grass | `env_samson_start`, `start` `24_samson_start` |
| Mossy cave shaft | Samson's opening stage | dark vertical shaft between rock walls | `gameplay_samson_shaft`, `system_samson_climb`, `start` `27_shell` |
| Above the clouds, lava | Kikira's opening stage | cloud floor, stone pillars over lava | `env_kikira_start`, `start` `12_lava_pits` |
| Sky fortress | Kikira's opening stage | floating blocks and a stone fortress in the clouds | `start` `17_floating_blocks`, `18_fortress` |
| Rocky cave with ammonites | Gamm's opening stage | fossil shells in yellow rock | `env_gamm_start`, `system_gamm_punch` |
| Dark forest | K.O.'s opening stage | purple light behind black trunks, green vine floor | `env_ko_start`, `system_ko_bomb` |
| Crab pit | level 04 | cave over a green pool | `boss_crab` |
| Red cliffs | level 05 | red rock, fang-lined pits | `env_l05` |
| Ice tower | level 06 | teal tower, frozen ledges, lavender sky | `env_l06` |
| Floating ruins | level 07 | ruined temple floating in a cyan sky | `env_l07` |
| Lavender plain | level 08 | open sky over green grass | `env_l08` |
| Purple crags | level 09 | dark mountains over pink rock | `env_l09` |
| Red-sky jungle | level 0A | jungle trees against a red sky | `env_l0a` |
| Tall forest | level 0B | bright trunks, yellow rock steps | `env_l0b`, `gameplay_l0b_run` |
| Yellow rock and crystal | level 0C | blue crystal cave below yellow rock | `env_l0c`, `gameplay_l0c_gamm` |
| Lava sunset | level 0D | purple and gold sky, lava pit | `env_l0d` |
| Ammonite slope | level 0E | steep slope with a giant fossil | `env_l0e` |
| Red forest | level 0F | pink sky behind dark trunks | `env_l0f` |
| Clouds again | level 10 | the cloud floor, now with Samson | `env_l10` |
| Castle interior | level 11 | red hall, skull balconies | `env_l11`, `gameplay_l11_run` |
| Skull castle halls | levels 12-15 | vines, stained glass, spikes | `env_l12`, `env_l13`, `gameplay_l13_run`, `env_l14`, `env_l15`, `system_gamm_spikes` |
| Throne hall | final stage | green throne room, pink-robed figure | `env_final`, `boss_final` |
| Boss arenas | stage ends | bridge, green palace, flesh rocks, temple roof, ice hall, star cave, waterfall, black halls | `boss_green_warlord`, `boss_blue_warlord`, `boss_yellow_warlord`, `boss_l1a`, `boss_ice_hall`, `boss_crystal`, `boss_waterfall`, `boss_dark_knight` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Green hopper | level 07 | green blob-like creature on the ruins | hops toward the hero | `gameplay_l07_run` |
| Red eye | level 09 | flying red eyeball | flies at the hero | `gameplay_l09_ko` |
| Slug | Samson's stage | small grey crawler | creeps along ledges | `start` `25_samson_shaft` |
| Blue shell creature | cave shaft | blue shell hanging under ledges | blocks the climb, hurts on touch **(verified)** | `start` `27_shell`, `system_samson_climb` |
| Whirlwind | Kikira's stage | small cyan twister | drifts through the air | `start` `13_fire_worms`, `17_floating_blocks` |
| Pink worm stack | Kikira's stage | pink segments stacked in the air | bobs up and down; took 2 life points on touch **(RAM)** | `start` `14_worm_stacks`, `20_fortress_end` |
| Giant whirlwind | Kikira's stage | screen-high tornado in a dark sky | carries Kikira up **(verified frame)** | `start` `16_whirlwind` |
| Giant red crab (boss) | level 04 | huge crab in a pool | | `boss_crab` |
| Green warlord (boss) | arena 16 | hooded warlord | teleports, rolls pink orbs; at zero life a green monster bursts out | `boss_green_warlord`, `boss_green_warlord_beast` |
| Blue warlord (boss) | arena 17 | hooded, blue | throws yellow orbs in the palace | `boss_blue_warlord` |
| Pink warlord (boss) | arena 18 | hooded, pink | green orbs in the dark | `boss_pink_warlord` |
| Yellow warlord (boss) | arena 19 | hooded, yellow | floats, cyan orbs; second form a winged demon | `boss_yellow_warlord`, `boss_yellow_winged` |
| Winged boss (boss) | level 1A | winged figure on the temple roof | dives and throws; second form a beast with a second bar | `boss_l1a`, `boss_l1a_beast`, `hud_boss_bars` |
| Reaper (boss) | arena 1B | winged reaper with skull spirits | | `boss_reaper` |
| Red bird-knight (boss) | arena 1D | red armoured bird | | `boss_ice_hall` |
| Pink imp (boss) | arena 1E | small pink imp on a cliff | | `boss_cliff_imp` |
| Crystal creature (boss) | arena 1F | green crystal cluster | floats in the star cave | `boss_crystal` |
| Serpent-woman (boss) | arena 20 | rises over the waterfall | | `boss_waterfall` |
| Golden dragon (boss) | arena 21 | dragon rising from water | | `boss_dragon` |
| Pink-robed sorcerer (final boss) | final stage | robed figure by the throne | double life bar (80 points, RAM); throws red orbs and pushes the hero back toward the left wall **(verified)**; not beaten here | `boss_final` |
| Dark knight (boss) | arena 22 | armoured knight | second form a bone dragon throwing crescent blades | `boss_dark_knight`, `boss_bone_dragon` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Heart | pick-up | lying on Kikira's fortress | restores life **(source; RAM: Kikira 6 before, 12 after the stage)** | `start` `19_heart` |
| Bell, crystal orb, potion, 1-up | pick-ups | stages **(source)** | not seen here | none: not met on the routes played |

## 5. Abilities
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Bell throw | Samson | none | small bell flies forward | `system_samson_bell` |
| Wall climb | Samson | none | grabs walls, climbs by repeated jumps | `system_samson_climb`, `start` `26_wall_jump` |
| Fireball | Kikira | none | small flame forward | `system_kikira_fire` |
| Charged fire | Kikira | hold B | glow, then a bigger flame | `system_kikira_charge`, `system_kikira_charged_fire` |
| Hover | Kikira | none | flaps to stay in the air | `system_kikira_fly` |
| Punch | Gamm | none | short punch, strong **(source)** | `system_gamm_punch` |
| Spike walking | Gamm | none | no damage on spikes | `system_gamm_spikes` |
| Bomb | K.O. | none | bomb bursts in front a moment later | `system_ko_bomb` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| Samson | hero, bell thrower, climber | everywhere | `env_samson_start`, `system_switch_menu` |
| Kikira | dragon hero | her stage, switch | `env_kikira_start`, `system_switch_kikira`, `start` `22_meets_samson` |
| Gamm | golem hero | his stage, switch | `env_gamm_start`, `system_switch_gamm` |
| K.O. | mouse hero | his stage, switch | `env_ko_start`, `system_switch_ko` |
| King and guards | story | intro throne room | `intro_throne` |
| Pink-robed sorcerer | final boss | throne hall | `env_final`, `boss_final` |

## Open questions
- Bell, crystal orb, potion and 1-up pick-ups were not met; Gamm's and K.O.'s opening stages were not played
  through, nor their bosses (the crab may be one of them).
- Boss names: the game shows none; the names here are descriptive.
