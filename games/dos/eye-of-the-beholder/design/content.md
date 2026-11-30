# eye-of-the-beholder - content (variety lens)

What the game is filled with: its places, opponents, things and people, shown as a reasonable variety rather
than a full list. The rules behind the content are in [systems.md](systems.md), the screens it appears on in
[interface.md](interface.md); the same shots appear there, overlap is intended. Notation: [README.md](README.md).
Check: `python3 tools/lenses.py dos/eye-of-the-beholder`.

## 1. Kinds of content
| Kind | In the game (count if known) | Shown here | Full list |
|---|---|---|---|
| Environments | 12 levels in four looks: sewers (1-3), dwarven ruins (4-6), drow (7-9), Xanathar's lair (10-12) **(source)** | sewer levels 1-3 | playbook Game structure |
| Opponents | more kinds on every level **(source: cluebook, levels 1-3)** | 5: kobold, giant leech, skeleton, zombie, kuo-toa | - |
| Items | weapons, armour, food, scrolls, keys, rocks **(source)** | rock, starting equipment | - |
| Abilities / spells | mage and cleric spells of levels 1-5 **(source)** | Magic Missile, Cure Light Wounds, Bless and the other first-level spells in the lists | - |
| Characters and people | 4 made by the player, NPCs below (up to 6 in the party) **(source)**; the Lords of Waterdeep in the intro | own party, pre-generated party, intro lords | - |

## 2. Environments
| Environment | Where | What sets it apart | Shots |
|---|---|---|---|
| Cave-in | level 1 start | the rubble behind the party | `gameplay_first_view` |
| Sewer corridors | level 1 | red brick, green slime floor | `env_l1_corridor_east`, `env_l1_corridor_west`, `env_l1_corridor_long`, `env_l1_junction`, `env_l1_dark` |
| Ladder | level 1, north-west dead end | a ladder on the wall | `env_l1_ladder` |
| Doors, drains, bones | level 1 | portcullis door with a switch, Tod Uphill's bones, a drain grate | `gameplay_door_bones`, `gameplay_drain`, `gameplay_lever`, `gameplay_door_open` |
| Middle sewers | level 2 | studded doors with buttons, drains, wall pipes | `env_l2_door`, `env_l2_corridor`, `env_l2_drain`, `env_l2_pipe`, `env_l2_side`, `env_l2_door_button` |
| Lower sewers | level 3 | darker brick, keyholes, floor pits | `env_l3_corridor`, `env_l3_lock`, `battle_kuotoa` |

## 3. Opponents
| Opponent | Where met | Family / picture | What it does | Shots |
|---|---|---|---|---|
| Kobold | level 1, behind the first door | small red humanoid with a dagger | walks up and stabs at once (3 damage) **(verified)** | `battle_kobold`, `battle_won` |
| Giant leech | level 1, south-west | brown worm with a round mouth | **(verified: seen)** | `battle_leech` |
| Skeleton | level 2, behind a button door | armoured skeleton with an axe, in pairs | comes out when the door rises, hits for 4 **(verified)** | `battle_skeletons`, `battle_skeleton_hit` |
| Zombie | level 2 | grey shambling man, alone or two | turned by the cleric ("EBO uses the power to turn undead!") **(verified)** | `battle_zombie`, `battle_zombies_two` |
| Kuo-toa | level 3 | green fish-man, in pairs | hits for 5 and 6 **(verified)** | `battle_kuotoa`, `battle_kuotoa_pair` |

## 4. Items and equipment
| Item | Type | Got from | What it does | Shots |
|---|---|---|---|---|
| Rock | missile | the floor at the start and elsewhere | thrown from the pointer **(verified)** | `item_rock_taken`, `item_rock_thrown` |
| Iron rations | food | every character's backpack at the start | refill the FOOD bar; can be dropped and taken back **(verified for dropping)** | `item_backpack_take`, `item_dropped` |
| Weapons, armour, spell book, holy symbol | starting equipment | character generation | in hand and on the body slots **(verified)** | `inventory_ryz`, `inventory_condi`, `inventory_cubi` |

## 5. Abilities and spells
| Ability | Who | Cost | What it does | Shots |
|---|---|---|---|---|
| Magic Missile | mage | one memorized slot | a bolt that killed a kobold in one cast **(verified)** | `battle_magic_missile`, `battle_won` |
| Cure Light Wounds | cleric | one prayed slot | heals the chosen character **(source)**; target prompt **(verified)** | `battle_cure_target`, `battle_cure_done` |
| Bless, Detect Magic, Shield, Shocking Grasp, Protect-Evil, Cause Light Wnds | mage/cleric level 1 | slots | listed in Memorize/Pray **(verified)** | `system_memorize`, `system_pray` |
| Turn undead | cleric | none | drives undead away **(source)**; message seen **(verified)** | `battle_zombie` |

## 6. Characters and people
| Who | Role | Where | Shots |
|---|---|---|---|
| RYZ, CONDI, EBO, CUBI | the player's party: human fighter, human paladin, dwarf fighter/cleric, elf mage | made in Character Generation | `system_party_done`, `inventory_ryz_info` |
| ALLABAR, ARIEL, VALANAW, TENMIYANA | the game's pre-generated party | shipped save | `extra_premade`, `inventory_premade` |
| The Lords of Waterdeep | quest givers | intro | `cutscene_lords`, `cutscene_throne` |
| Xanathar's servants ("Master....") | the enemy | intro crystal ball | `cutscene_master`, `cutscene_solution` |

## Open questions
- Flinds (level 3), level 4+ monsters, rations and scrolls on the floor, NPCs to recruit: not reached in this run.
