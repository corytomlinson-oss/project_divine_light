# Project: Divine Light

## Development Handover & Design Document

This document is the canonical design reference for *Divine Light*, a retro high-fantasy RPG developed for the Retroid Pocket 6. Keep this file intact to restore development context when resuming work.

---

## Current Status

| Phase | Status |
|---|---|
| Game Design Document | Complete |
| Dev Environment Setup | Complete |
| Godot Project Created | Complete — `c:\vs_workspace\games\project_divine_light\divine-light\` |
| Implementation | Milestones 1-30 built: the whole game is playable start to finish. Remaining: **31, the Android APK** (waits for the Retroid). Cory has playtested through Milestone 24 + the Act I finale; 25b-30 await his playtest. |

**Completed:** Milestone 1 — Player character moves on a TileMapLayer overworld. Camera2D follows player. Grid-based tile movement (16×16 tiles, 96px/sec).

**Completed:** Milestone 2 — Random encounter triggers after 10–20 steps. Scene switches to Battle screen. Enter returns to overworld.

**Completed:** Milestone 3 — Turn-based battle: Attack/Defend/Run cursor menu, enemy HP bar, damage/defend/victory/defeat states. Window set to 960×540 for PC development.

**Completed:** Milestone 4 — Party system: Combatant data class, 4-member party with individual stats, round-based action selection per member, AGI-sorted turn execution, KO state with greyed HP labels.

**Completed:** Milestone 5 — Full action menu: 5-option main menu (Attack/Skill/Item/Defend/Run), class-specific skill submenus, item submenu (placeholder), Escape to go back. Qi system live for Ryn (builds on Attack, shown as pip display). MP tracking for Vael/Lyra/Silas. INT-based damage formula for magic skills vs ATK-based for physical.

**Completed:** Milestone 6 — Status system: colored HP bars (green/yellow/red) added dynamically per party member, level display in party panel, XP + level-up system with fixed stat gains per class, full HP/MP restore on level-up, level-up message queue after victory. GameManager autoload singleton added — party HP/XP/level now persists across battles.

**Completed:** Milestone 7 — Enemy groups + targeting: 1–3 enemies per fight (10 encounter groups, 20% single / 50% pairs / 30% triples), player selects target with arrow keys (yellow cursor), dead enemies grey out and skip their turn, XP sums across all enemies in the group. Enemy UI (sprites, name labels, HP bars) built dynamically so layout scales to group size.

**Completed:** Milestone 8a — Vael full skill set (12 skills, level-gated). New systems: buff system (DEF/ATK buffs with round duration), stun, Taunt (forces enemy targeting), Sanctuary (nullifies next hit), Purify (status clear), AoE holy damage (Consecrate), ally targeting cursor for single-ally skills (Guard/Sanctuary/Purify). Skill menu scrolls when list exceeds 5 visible slots. F1/F2 debug keys for instant level up/down (capped at level 35).

**Completed:** Milestone 8b — Ryn full skill set (12 skills, level-gated, all Qi-based). New systems: AoE physical (Sweep), stun-only with no damage (Pressure Point), defense-piercing damage (Ki Burst — half defense), multi-hit (Storm Flurry — 3 hits, total shown), AGI debuff (Crippling Strike — halves enemy AGI for 2 rounds, affects next round's turn order), AoE heal (Healing Wave), Rising Dragon (max Qi cost, guaranteed stun).

**Completed:** Milestone 8c — Lyra full skill set (4 elemental stances, 11 spells, level-gated). New systems: stance tracking (Fire/Ice/Lightning/Earth, starts Fire, persists across battles), stance switching consumes the turn action (skill menu shows current stance's spells + "Switch: X" entries for the other three), Burn DoT (3 rounds, ticks each round alongside buffs, can finish off enemies mid-round), Freeze/Paralysis (reuse the stun system), AGI slow (reuse Crippling Strike's debuff pattern, 1 round), AoE ice/lightning/earth spells, DEF-down debuff (Quake). Row-dependent Tremor behavior deferred — combat doesn't have front/back rows yet, so Tremor and Silas's future Vanish are scoped as row-independent until that's built as its own milestone. Summons (Ignus/Glacius) also deferred — big enough mechanic (temporary independent combatant) to warrant its own pass rather than folding into 8c.

**Completed:** Milestone 8d — Silas full skill set (12 skills, level-gated) — **Milestone 8 (Class Skills) is now fully complete for all four classes.** New systems: Poison DoT (3 rounds, Envenom/Toxic Cloud) and Bleed DoT (4 rounds, Purify-only cure, Lacerate) — both tick alongside Burn in `_tick_dot()` and can stack simultaneously on the same target since they're tracked as separate fields. Evasion (Vanish — 50% dodge chance on incoming attacks for 1 round) and enemy accuracy debuff (Smoke Bomb — 30% miss chance on the debuffed enemy's own attacks for 2 rounds), both checked in `_execute_enemy_turn()` before damage resolves. Expose and Death Mark reuse the DEF-down debuff pattern from Lyra's Quake. Flurry reuses Storm Flurry's multi-hit effect with a configurable `hits` count (4 instead of 3). Purify now also clears poison and bleed, not just stun. Also fixed a latent bug from 8c: negative `def_buff` (debuffs) was only ever applied when the *enemy* attacked the party, never when the *party* attacked a debuffed enemy — meaning Quake's DEF-down had no actual effect on damage dealt to it. All party-vs-enemy physical damage formulas now correctly subtract `target.def_buff`.

**Completed:** Milestone 9 — Items & Inventory: real inventory data replaces the hardcoded item-menu stub. `GameManager.inventory` (Dictionary, item name → count) persists across battles the same way the party does, starting stock Potion x10 / Elixir x3 / Ether x5 / Antidote x5. Item menu now lists only items with count > 0 and shows live counts ("Potion x10"), reuses the same ally-targeting cursor flow Vael's Guard/Sanctuary/Purify already used, and decrements the count on use. Four items to start: Potion (50 HP), Elixir (120 HP), Ether (30 MP), Antidote (cures Poison). Bleed intentionally has no item cure — the design doc scopes it as Purify-only, so no "Remedy" cure-all item was added to avoid contradicting that. Item list also scrolls if it ever exceeds 5 entries (shares the scroll system the skill menu already had).

**Completed:** Milestone 10 — Combat formula completion. RES stat added (new `Combatant.res_stat` field + `res` growth per class in `LEVEL_GAINS`, matching the README's Stats tables) and now subtracted from every magic-based damage formula (Vael's holy spells, all of Lyra's elemental spells) — magic damage is no longer unmitigated. AGI-based crit system added: `_crit_chance()` = `min(50, agi / 4)`, rolled independently on every instance of party-dealt damage (including per-hit on AoE loops and multi-hit skills like Flurry/Storm Flurry, matching "each hit rolls for crit independently"), doubling damage on a hit and tagging the message with "CRIT!". Crit is party-only for now — enemies don't roll crits against the party. Run/Escape now actually rolls: base 50% + 2% per point of average party AGI vs average enemy AGI difference, clamped 10–90%; failure shows "Couldn't escape!" and returns to the action menu instead of always succeeding instantly. Boss-fight escape lockout is still a no-op since bosses don't exist yet.

**Completed:** Milestone 11 — Formation & rows. Party members now have a `row` ("front"/"back"), defaulting to Vael+Ryn front / Lyra+Silas back. New "Swap Row" action added to the main battle menu (6 options now — Attack/Skill/Item/Defend/Swap Row/Run — the action menu scrolls to fit, reusing the same scroll system the Skill/Item menus already had); swapping is a queued action resolved in AGI turn order like Attack or Defend, not an instant menu shortcut. Back row reduces melee damage both dealt and received by 25% (`_row_mult()`), applied to every physical/melee-classified formula; magic and Ryn's Ki Blast (explicitly "ranged") are unaffected by row. This unblocks the five skills that were scoped row-independent back in Milestones 8c/8d: **Shadow Strike** now requires the front row to even appear in Silas's skill menu; **Vanish** now actually moves Silas to the back row (not just a flavor no-op); **Tremor** shows as "Tremor" (single-target) from the front row or "Tremor (AoE)" (reduced damage, hits all enemies) from the back row, computed live off Lyra's current row when the skill menu opens; **Ki Blast** is flagged `"ranged": true` so it deals full damage regardless of Ryn's row; **Divine Shield** now only buffs allies sharing Vael's row, not the whole party. Party HP labels show a compact row tag (F/B) and the turn-selection header shows the full row name. **Scoped out:** the outside-battle Formation menu (README's "Select: Formation menu") wasn't built — there's no overworld menu system at all yet (Player.gd only handles movement), so row swaps are battle-only for now, at the cost of a turn like the design doc specifies for in-battle swaps.

**Completed:** Milestone 12 — Save/load core system. `Combatant.to_save_dict()`/`load_save_dict()` serialize progression state (level, xp, xp_to_next, hp/max_hp, mp/max_mp, qi/max_qi, atk, defense, int_stat, res_stat, agi, row, stance, is_ko) to/from a Dictionary — battle-transient state (buffs, stun, DoTs, evasion) is deliberately excluded since it's not meant to persist between sessions. `GameManager.save_game(slot)`/`load_game(slot)` write/read `user://saves/slot_N.json` (3 slots) via `JSON.stringify`/`JSON.parse_string`, covering `party` and `inventory`. Load mutates the existing `Combatant` objects in place rather than replacing them, since other code (Battle.gd) holds direct references to `GameManager.party` members. No real triggers yet (that's Milestone 22, once inns/bosses/regions exist to trigger off of) — for now, debug keys **F5** (save to slot 1) / **F6** (load slot 1) on `GameManager` (works from any scene, since it's the autoload) are the only way to exercise it. A `party_loaded` signal fires after a successful load so the Battle screen's HP/level display refreshes immediately, instead of sitting stale until the next action resolves.

**Completed:** Milestone 13a — Dungeon tech. `Player` was extracted from Overworld into its own reusable scene (`scenes/player/Player.tscn`) so Dungeon scenes can instance the same movement/collision code instead of duplicating it. Wall collision and doors/stairs are both grid-based, not physics-based — `Player.gd` checks the destination tile's atlas coordinates before allowing a move (`(1,0)` = wall, blocked) and after completing a move (`(2,0)` = door/stairs, triggers a scene transition looked up from the current map's own `get_door_destination(cell)`). The placeholder tileset grew a third tile (gold, 48×16 now) for this. `GameManager` gained `current_location`/`current_scene_path`, set by each map scene's own `_ready()`, so `Battle.gd` knows which enemy table to draw from (`ENCOUNTER_TABLES`, keyed by location) and which scene to return to after battle/escape — replacing two places that used to hardcode `Overworld.tscn`. The Cathedral got one hand-built test room (`scenes/dungeon/CathedralDungeon.tscn` + `scripts/dungeon/Dungeon.gd`, walled border, one entrance/exit door) with a placeholder stat-only enemy table (Fallen Priest/Cursed Paladin/Shadow Acolyte) — their README-described abilities (DEF debuff, stun, buff allies) need an enemy-ability system that doesn't exist yet, so that's deferred to Milestone 20a. **Discovered along the way:** the Milestone 1 hand-painted Overworld map has zero wall tiles anywhere (259 floor tiles, no walls) — the wall tile type was registered but never painted, so overworld collision is a no-op today even though the underlying mechanism is shared and fully working (proven by the Cathedral's walled room). Also found during playtesting: returning from a battle used to always reset the player to the map's fixed spawn point instead of where the encounter actually triggered (pre-existing since Milestone 2, just newly noticeable). Fixed via `GameManager.pending_spawn_position`/`has_pending_spawn`, stashed right before entering battle and consumed on the next map load — covers victory, defeat, and successful escape, in both the overworld and dungeons, without affecting door transitions. Verified headlessly — see CLAUDE.md's Milestone 13a section for how, since `--script`-mode testing needed a workaround for autoloads.

**Completed:** Milestone 13b — Procedural dungeon generation. `DungeonGenerator` (pure logic, no scene dependencies — `scripts/dungeon/DungeonGenerator.gd`) replaces 13a's fixed test room with the three-layer approach from the design decision: a hand-authored **template** (room count range, room size range) drives a procedural **room graph** — a random tree where every parent-child pair sits exactly one grid step apart, so every room is reachable by construction and corridors never need to route around a third room — which drives a procedural **tile layout** (rooms centered in a slot grid, corridors carved between centers, then a wall shell added automatically around every exposed floor edge). Anchors: entrance = tree root, boss = deepest room, captive = the midpoint of the entrance→boss path (or any spare room if that path has no midpoint) — both entrance and boss rooms get a door tile (either leads back to the overworld, same dual-exit pattern as 13a), captive gets a new 4th placeholder tile (violet) marking its room, purely for testability, since there's no rescue mechanic yet. Seeds are lazily rolled once per dungeon (`GameManager.get_dungeon_seed()`, using the global RNG for that one *pick* only — never for the generation itself) and now persist through `save_game()`/`load_game()` alongside party/inventory, so re-entering a dungeon — even in a save loaded fresh — reproduces the exact same layout. `Player.snap_to()` places the player at the generated spawn point directly. **Fixed during playtesting:** returning from a battle fought away from the entrance was resetting the player back to the entrance instead of where the fight happened — which also made other rooms look unreachable, since getting yanked back after every fight meant never walking far enough uninterrupted to actually reach them. Both map controllers (`Overworld.gd`/`Dungeon.gd`) now decide for themselves, in their own `_ready()`, whether to restore a stashed battle-return position or use their own default/generated spawn — previously `Player.gd` tried to make that call itself, but its `_ready()` runs before its parent map's, so the map's own spawn logic was silently clobbering the restored position right after. Verified headlessly across 200+ seeds: room count always within template range, entrance/exit/captive always distinct and correctly tagged, every room reachable from the entrance (confirmed with a dedicated 500-seed sweep after this bug surfaced), wall shell always sealed with no gaps, same-seed regeneration always byte-identical, and battle-return positions now survive a full scene reload in both the overworld and the dungeon. **Also fixed:** the camera was pinning the player to the bottom-right corner of the screen instead of centering them — a Milestone 1 leftover offset that only mattered once navigating actually depended on seeing your surroundings in all directions, which a maze needs and the open overworld never demanded. Player's `Camera2D` now centers correctly.

**Completed:** Milestone 14 — Boss encounters. Bosses are **visible, fixed encounters** rather than random ones — a new placeholder tile (crimson, tileset now 80×16) placed by `DungeonGenerator` just inside the boss room's door (same offset pattern as the player's dungeon-entry spawn), and walking onto it always starts the fight, no step-counter roll involved. **Multi-phase:** `Combatant` gained `is_boss`/`boss_phase`/`phase_hp_thresholds`; `Battle.gd` checks the boss's HP fraction once per its own turn (not the instant a threshold is crossed, so it reads as "recoils, then comes back stronger" rather than interrupting whatever just hit it) and on crossing a threshold permanently raises its ATK and, from then on, layers a DEF-down debuff onto whichever party member it hits — real per-phase skill kits (the README's boss-specific abilities like the Fallen Guardian's corrupted holy magic) need an enemy-ability dispatch system that doesn't exist yet, so this milestone proves the phase *mechanism*, not final boss content. **Escape is blocked** in any battle with a boss enemy present. **Boss XP is a flat large number** (300 for the test boss) rather than a formula — "should push the party at least one level" is satisfied by the number itself, no new system needed. **Defeated bosses stay defeated:** `GameManager.defeated_bosses` (now persisted through save/load alongside dungeon seeds) reverts the trigger tile to plain floor on the next visit, so a beaten boss can't be re-farmed. The Cathedral's boss room now hosts a placeholder test boss ("Hollow Warden") — clearly not the real Fallen Guardian, which is Milestone 20a's job once Act I content exists. Verified headlessly: 300-seed sweep confirming the boss trigger is always distinct from the other anchors, correctly tagged, and reachable; boss encounter setup (single enemy, `is_boss` flag, correct stats); escape lockout firing only in boss battles; phase transition (ATK increase + debuff application, and that it doesn't re-trigger past its only threshold); victory marking the boss defeated and that surviving a save/load round-trip; and the dungeon repainting a defeated boss's tile as floor on the next load.

**Roadmap restructured (2026-08-06):** what used to be milestones 15 (Sprites & tiles) and 16 (Music & sound) — one monolithic art pass and one monolithic audio pass, done all at once late in the project — are now split into per-content art/music passes so art gets generated section by section as content is actually written, instead of waiting until everything exists. See CLAUDE.md's Roadmap restructuring section for the full reasoning and the new milestone numbers (15–25).

**Completed:** Milestone 15 — Equipment & gear. Five slots per character (Weapon/Armor/Helmet/Gloves/Accessory) on a new `Combatant.equipment: Dictionary`. Stat bonuses from gear are applied by directly adding/subtracting from the character's own `atk`/`defense`/`int_stat`/`res_stat`/`agi`/`max_hp`/`max_mp` fields on equip/unequip (`scripts/systems/Equipment.gd`, new `class_name Equipment`) rather than a separate bonus layer — every existing combat formula already reads those fields, so gear flows through for free without touching ~40 call sites, the same way level-up gains already do. Weapons/Armor/Helmet/Gloves are class-locked; Accessories are universal, per the design doc. **Full Set Bonus:** `Equipment.has_set_bonus()` checks whether Armor+Helmet+Gloves+Accessory are all equipped and share a `set_id` — one real bonus is wired up end-to-end (Vael's Holy Guardian Set, "all buff skills last 1 extra round," now actually extends Guard/Fortify/Divine Shield/Battle Hymn from 2 to 3 rounds); the other 11 sets from the design doc are documented but not yet mechanically implemented, since there's no real loot to award them through until Act I/II content exists — add each as its own set gets used, same pattern as this one. **New equip screen** (`scenes/equip/Equip.tscn`) — the game's first overworld-accessible UI, opened with **E** from `Player.gd` (works from both the overworld and dungeons, since Player.gd is already shared): character select → slot list → item picker, all list-based like Battle's existing menus. Deliberately *not* the full "B = main menu" shell from the design doc's controller mapping — Formation/Inventory/Party-status screens don't exist yet either, so this is a single-purpose key straight to the one screen that exists. Starter placeholder gear (one weapon per class, Vael's full Holy Guardian Set, one universal accessory) seeded into `GameManager.inventory` so the system is testable without a shop/loot system, which doesn't exist yet. Equipment now round-trips through save/load alongside everything else. Verified headlessly (37 checks): stat math on equip/unequip including re-equip not double-stacking, class-lock enforcement, universal-accessory behavior, set-bonus detection at each of the 4 pieces, the buff-duration bonus actually changing Battle.gd's behavior (and not leaking to other characters), inventory filtering, save/load round-trip, and the equip screen's full navigation flow (character → slot → item → equip → back). **Fixed after playtesting:** the equip screen only ever announced the Holy Guardian Set once fully complete, with no indication of partial progress — easy to end up 1 piece short (especially the universal accessory, which can land on the wrong character by accident) without any explanation why the bonus isn't kicking in. It now shows live progress ("Holy Guardian Set: 3/4 equipped") whenever at least one piece is on, and tags set pieces in the item list with their set name so it's clear which items belong together.

**Completed:** Milestone 16 — Current-content art & music pass. Everything built so far now has real art and sound, almost all of it generated in code: hand-placed pixel-art walk cycles for all four party members (Vael wired in as the player, with directional walking), hand-placed battle sprites with idle animations for all 8 enemies, the Overworld and Cathedral tilesets, a code-generated corrupted-forest battle background, the party standing on the battle screen (FF6-style formation grouped by row, with attack/hit/KO animations), 10 synthesized chiptune sound effects and 4 synthesized music tracks (Overworld, Cathedral, battle, boss) that loop after their intros. The action menu and party panel frames are deferred for lack of screen space. Full detail in `CLAUDE.md` and `ASSETS.md`.

**Completed:** Milestone 17a — Pixel rendering & text (first of four UI/UX polish slices). The game now renders at a true 320×180 and scales by whole pixels (6× on the RP6), with sharp texture filtering. All text uses the m5x7 pixel font. A pointing-glove cursor replaces the typed `>` in every menu. Ryn's Qi pips are drawn as pixel dots, and the level-up message fits the message box. Next: 17b (battle-screen layout), 17c (controller + pause menu), 17d (transitions). Spell & combat effects were split out into their own milestone, now Milestone 18.

**Completed:** Milestone 17b — SNES-style battle layout. The battlefield is taller, with enemies on the left and the party on the right standing on the same ground. Messages appear in a banner across the top only while there's something to say. The bottom has three framed windows: commands (or the enemy list while targeting), and party HP/MP/Qi for everyone. The glove points at the enemy sprite itself when targeting, and long lists show scroll arrows.

**Completed:** Milestone 17c — Controller & pause menu. A real input map for keyboard and gamepad (WASD now works too), hold-to-repeat in every menu, and a pause menu on B/Start with a party summary and Equip. In battle: X opens Items, Y defends, L1/R1 switch between members who haven't chosen, and B steps back to change the previous member's choice. The first action of a round plays right away, and a blinking arrow replaces the "Press Enter" prompts.

**Completed:** Milestone 17d — Transitions & feedback, which completes Milestone 17 (UI/UX polish). Every scene change fades through black. Random encounters and bosses start with an FF-style effect: two flashes, then the screen breaks into a mosaic and goes dark, with a new encounter sound. Battle messages move on by themselves (A skips ahead), and damage and healing numbers float over whoever was hit or healed. Next: Milestone 18 — Spell & combat VFX.

**Completed:** Milestone 18a — Combat effect system. Every action now plays a code-drawn effect: slashes, bursts, projectiles, lightning bolts, light pillars, sparkles, shields, clouds, screen flashes and shakes, each in its element's colors. The effect plays first and the damage lands with it. Seven new synthesized element sounds (fire, ice, thunder, earth, holy, heal, poison). Every skill in the game already has a fitting effect; 18b-18c hand-tune each class.

**Completed:** Milestone 18b — Vael and Ryn effects. All 24 of their skills are hand-tuned: holy pillars, a holy lightning strike, shield rings and sparkling buffs for Vael; ki blasts, flurries of slashes, a sweeping kick, stun stars and a rising dragon pillar for Ryn.

**Completed:** Milestone 18c — Lyra and Silas effects. Lyra's spells escalate in three tiers per element (e.g. Ember → Flare → Inferno), with ice and rock spikes for Blizzard, Glacier and Quake, and stance switches sparkle in the new element's color. Silas gets violet shadow blades, poison clouds, sinking debuffs and a layered Shadowstep finisher. Claude's judgment calls while Cory was away are logged in `DECISIONS.md`.

**Completed:** Milestone 18d — Status markers & polish, which completes Milestone 18. Tiny pixel icons show poison, burn, bleed, stun, buffs and debuffs (above enemies, and in each party member's row). Poison, burn and bleed puff an effect each time they tick. Items are tossed to whoever they're used on. Bosses visibly enrage at their phase change (flash, shake, thunder) and stay tinted red. Next: Milestone 19 — Cutscenes (19a system + movie mode, 19b intro movie), then Act I content from Milestone 20a (The Cathedral).

**Completed:** Milestone 19a — Cutscene system + movie mode. Cutscenes are plain-text scripts in `data/cutscenes/` (e.g. `say Frank: This way!`, `move frank left 3`): characters walk, turn and emote on the real map, a name-tagged dialogue box types out lines, the camera pans, and the screen fades. Movie mode plays full-screen pixel "movie" shots (pictures, pans, captions, a title card), and Start skips a movie. Scenes can record story flags, which are saved with the game. Try it with F7 (demo scene) and F8 (demo movie) on any map.

**Completed:** Milestone 19b — Intro movie and title screen, which completes Milestone 19. The game now opens on a title screen (New Game / Continue). New Game plays a one-minute pixel-art intro: the Light and the four pure souls of each age, Valdris at dawn, Vorath revealed beneath a cracking sky, the Unraveling, and the four heroes at sunset, ending on the "Divine Light" title. It has its own synthesized theme, and Start skips it.

**Completed:** Milestone 20a — The Cathedral, the first Act I slice. New Game now asks whose light awakens first (Vael for now; the others arrive with their dungeons). Vael wakes alone in the corrupted Cathedral, frees Frank, and must get past the Hollow Warden, which telegraphs its Crushing Blow a turn early. Frank helps with a blinding vial and an emergency potion. Outside is the Forest Heartlands overworld and the village of Verdance: villagers to talk to, an inn, and Frank's stall (supplies, and revival for fallen allies). Enemies now have real behaviors from the design doc (wolves strike twice, priests curse the party's defense, and more), bosses fight in phases, and holy damage hits the Fallen Guardian's weakness. The Cathedral also has its rescue version, where the Fallen Guardian holds Vael, for the other characters' routes. Battles pay gold, a party wipe is Game Over, and rescued allies join at the party's level. Next: 20b, The Monastery.

**Completed:** Milestone 20b — The Monastery. Ryn is now playable: wake in the corrupted Monastery, free Frank, and get past the Sparring Master, who settles into a counter stance (strike into it and get hit back). On other routes the Monastery holds Ryn captive behind the Corrupted Grandmaster, who acts twice a round and later counters every physical blow. New enemy behaviors: counter stances, berserk warriors who hit their own allies, and multi-hit monks. Frank's lines now name whichever dungeon comes next on your route. Next: 20c, The Observatory.

**Completed:** Milestone 20c — The Observatory. Lyra is now playable: wake beneath a cracked star-dome, free Frank, and burn through the Void Sentinel, a construct that shrugs off blows but can't stand fire. On other routes the Observatory holds Lyra captive behind the Void Archmage, whose spells cycle through fire, ice and lightning and who becomes immune to your strongest element halfway through. New enemy behaviors: Silence (no skills for a turn), Void Mages whose shifting aura changes their weakness, and fast familiars that inflict random ailments. Next: 20d, The Underground Guild.

**Completed:** Milestone 20d — The Underground Guild, Edenmere and the end of Act I, which completes Milestone 20 (Act I content). Silas is now playable: wake in the Guild's cellars and outfight the Corrupted Enforcer's dirty tricks. On other routes the Shadow Lord holds Silas and calls in Shadow Thieves halfway through. New enemy behaviors: thieves that steal your items (win to get them back) and cutthroats that poison and bleed in one strike. Edenmere, the busy market town in the south-east, has an inn, an item shop, an armory with Act I's steel-tier gear, and a shrine that heals once per dungeon trip. When the fourth hero is rescued, the party gathers, Frank points the way to the three corrupted kingdoms, and Act I ends ("Act II - The Purge: coming in a later update"). All four characters can start the game, and each route runs through all four dungeons. Next: Milestone 21, the Act I art & music pass.

**Completed:** Milestone 21 — Act I art & music pass. Everything Act I added now has real, hand-made art and music:
- **Enemies:** the four dungeon bosses (a tarnished Fallen Guardian, the Corrupted Grandmaster mid-punch, the hovering Void Archmage, the Shadow Lord with venom daggers), the three escape bosses, and all nine dungeon enemies.
- **People:** Frank finally has a face: a traveling merchant with a wide hat and a big pack. Thirteen townsfolk give Verdance and Edenmere their own people.
- **Places:** the Monastery, Observatory and Guild have their own tilesets (floorboards and paper screens, brass star charts, wet cobbles and brick), and every dungeon has its own battle backdrop.
- **Music:** a town theme plus a theme for each of the Monastery, Observatory and Guild.

Next: Milestone 22, save/load triggers.

**Completed:** Milestone 22 — Save / load. Saving is real now: a save screen with three slots shows each save's party, location, play time and gold. You can save at inns, at Edenmere's shrine, and from the pause menu anywhere on the overworld, and the game quietly autosaves to its own slot after every boss, rescue and escape. Saves put you back exactly where you were. Closing the game (or pressing Home on the Retroid) makes a one-time suspend save, and the title offers Resume to pick up right there; a fight in progress restarts from its beginning. Next: Milestone 23, exploration & loot (the Android build moved to 24).

**Completed:** Milestone 23 — Exploration & loot. **23a:** dungeons have treasure chests. Wooden chests hold potions, ethers, gold and the odd accessory; gilded chests hold the captive's Act I armor set (Holy Guardian in the Cathedral, Iron Monk in the Monastery, Arcane Scholar in the Observatory, Shadow Walker in the Guild). In your starting dungeon the set is sealed until the warden falls, so the solo escape stays a real fight; come back for it. All four set bonuses work now: Vael's buffs last a round longer, Ryn's attacks build extra Qi, Lyra changes stance for free, and Silas's Vanish makes him untargetable. Unopened chests show on the map. **23b:** every dungeon has two dead-end side rooms worth finding: a healing spring, or a vault of the best chests (some locked; Silas can pick them). And now and then a chest is a mimic, a tough fight that guards a rich hoard (watch for teeth at the seam). **23c:** the Forest Heartlands is about three times bigger, with the dungeons spread across it, a river with two bridges, a lake, chests off the road, and three hidden clearings reached by secret paths through the trees, each with an accessory found nowhere else. Fights on the overworld come a bit less often, since the walks are longer. **Map fixes after Cory's playtest (2026-10-20):** a dungeon map now shows the start of every corridor leading out of the rooms you've seen, so a missed doorway reads as a passage into the dark, and the top-right corner counts chests opened ("Chests 7/9"). Once a dungeon's boss is down, fights there come a fifth as often, and none at all once every chest is open. Next: Milestone 24, Act I side quests (then the Android build for the Retroid Pocket 6, now Milestone 28, after Act II). Side quests for Act II (26) and Act III (30) are on the roadmap too.

**Completed:** Milestone 24 — Act I side quests. Each dungeon after your first is now locked up tight: chained by the villagers (the Cathedral), barred to all but pilgrims (the Monastery), star-locked (the Observatory) or shut to anyone without the password (the Guild). The townsfolk of Verdance and Edenmere know the way in, and each dungeon takes two quests to open: hunt the grey wolf blighting the farmer's field, carry the sexton's key back from Edenmere, gather silverleaf for a pilgrim's token, recover a wrecked cart's cargo, catch a cutpurse, coax a password out of a retired thief. Three marked monsters wait on the overworld for the hunts. Quests pay XP and gold, more later in the act, and the second of each pair hands over the key. A new **Quests** page in the pause menu shows what to do next, the map marks where to go, and in town a gold **!** floats over anyone with a quest for you (a **?** over anyone a quest is waiting on). Next: Milestone 25, Act II (the Android build moved to 28, after Act II).

**Act I finale movie:** rescuing the fourth hero now ends Act I with a minute-long animated movie set to a new theme. The bosses you fought fall one by one, each struck down by the newest hero in your party with their own signature effect, and each freed captive steps out of the light to join the line. Then the four stand together, the three kingdoms of Act II flash by in snow, sand and rain, Vorath looms, and \"Act II - The Purge\" takes the screen.

**Completed:** Milestone 25a — Act II foundations (nothing new to play yet). The world can now grow past the Forest Heartlands: each Act II kingdom gets its own region map, reached by a border road off the forest's edge (a mountain pass to the north, roads west and east), opening in order as each kingdom is freed. A corrupted region is drained to a cold violet-grey with thorny blight choking some paths; when its kingdom's boss falls, the color washes back across the land, the brambles wither, and new ways open. Act II dungeons have several floors joined by stairs, with guardians standing on the stairs and the kingdom's boss at the bottom. The roads stay closed until Nordveil is built in 25b.

**Completed:** Milestone 25b — Nordveil, and Act II begins. After Act I, the mountain pass above the Cathedral climbs to the Northern Tundra: a frozen land drained grey and violet by the Frozen Sovereign's blizzard, with a frozen river, brambles of blight sealing off a valley, and a hidden clearing. Nordveil huddles in the snow with its armory boarded up and its shrine dead; the captain points the way up the mountain road to the Frozen Citadel. Four floors of ice: sliding sheets of ice to cross, chests sealed in ice that only Lyra's Fire stance can melt, the Frost Warden guarding the stairs to the inner sanctum, and the three-phase Frozen Sovereign at the top (freezing steel, then two Ice Knights and a blizzard every round, then he swallows his knights and goes berserk). The tundra brings its own enemies (Frost Wraiths, Corrupted Knights, Tundra Trolls, Blizzard Hawks) and new tricks: party-wide slows, freezes, trolls that only hit the front row. The Act II armor sets arrive (the Citadel holds the armors, Nordveil sells two accessories), and wearing a full set now changes a hero's colors, Act I sets included. Free Nordveil and the color washes back across the tundra, the townsfolk pour out to celebrate, and a short movie marks the victory; the town reopens with warm windows, a working shrine, Frostforged gear and Hi-Potions. Next: 25c, Duskara.

**Completed:** Milestone 25c — Duskara. With Nordveil free, the west road out of the forest crosses into the Duskara Wastes, baking under the Burning Tyrant's heatwave: dunes, a dried-up oasis, brambles of blight in a canyon and an alcove, and a hidden clearing with the Sunstone Ring. Duskara bakes too, one house buried to the roof in sand. Down in the Sunken Sanctum, burning floors scorch anyone who cuts across them (or walk the long way round), old levers open sealed chambers full of treasure, the Blazing Sentinel sets the whole party alight, and the Burning Tyrant turns the arena to fire before switching between ice and lightning faster than Lyra can keep up. New enemies: Sand Vipers that poison every bite, Dust Golems that shrug off earth magic, Scorched Mages that burn the front row, and Dune Marauders that steal. Free Duskara and the heat breaks, the oasis fills again, the town celebrates, and the Sunsteel forge opens. Next: 25d, Selavon.

**Completed:** Milestone 25d — Selavon, and the end of Act II's kingdoms. The east road out of the forest reaches the Selavon Coast, lashed by the Drowned Admiral's endless storm. Selavon's harbor quarter is underwater. Out at the end of a pier, the Drowned Fortress floods room by room — wade through and enemies that catch you in the water are quicker — and lightning rods on its walls strike in a rhythm you learn to count. The Admiral's First Mate moves faster than Silas, and the Admiral himself raises Sea Specters, wraps the arena in a storm, and finally charges a bolt that only a well-timed Defend or Vael's Sanctuary will survive. New enemies: paralyzing Sea Specters, Coral Brutes that shrug off ice, Tidal Witches that heal their allies, and Storm Gulls. Free Selavon and the sea goes calm, the harbor drains, the merchants shower you with gifts, and Act II's kingdoms are all free — Act III, the Blighted Maw, comes later.

**Completed:** Milestone 26 — Act II side quests. Each kingdom's dungeon is now locked until you help its town first: recover a fallen scout's Ember Seal to melt the Citadel's gate of black ice, take the Sun Disc back from a marauder chief to open the Sanctum, salvage a tide chart from a wrecked boat to find the way to the Drowned Fortress. Once a kingdom is free, two more townsfolk ask for help — a lost axe, a white wolf called Snowmane, crimson dye-root, a rampaging dune golem, a sailor's compass, a coral-crusted Reef Horror — for XP, gold and potions, and finishing a kingdom's last request earns its blessing: a permanent boost to the whole party's RES, DEF or AGI.

**Completed:** Milestone 27 — Act II art & music. Act II has its own sound now: a cold, wide theme for the Northern Tundra, a heat-shimmer Phrygian one for the Duskara Wastes, a seafaring one for the Selavon Coast, and a theme for each kingdom's dungeon (an icy organ in the Citadel, a ritual drum in the Sanctum, a drowned heartbeat in the Fortress); corrupted towns echo their region until they're freed. The three kingdom bosses — the Frozen Sovereign, the Burning Tyrant and the Drowned Admiral — have their own hand-drawn sprites.

**Completed:** Milestone 28 — Act III, and the end of the game (not yet playtested). With all three kingdoms free, a road south of the Guild leads into the Blighted Reach, a land of ash and dead trees around a sealed portal. At its edge is the Threshold, the last free town: a free inn, a shrine without limits, the best gear in the world, and refugees from every kingdom. Three quests in order build the Portal Key: the frame from a Hollow Custodian at a ruined shrine, a shard of pure light from Nordveil's priestess, and Frank to bind them (he seems to know a little too much about the place). Below the portal is the Blighted Maw, five floors deep: a frozen floor, a burning floor, a drowned floor, the depths, and Vorath's chamber. Inside are the last armor sets (Divine Champion, Rising Force, Cosmic Conduit, Death's Hand), and Vael learns Resurrection. Vorath fights in three phases. In the second he turns immune to a new element every turn. In the third, Frank steps in, speaks his true name and fights alongside you, while Vorath begins the Final Unraveling: four turns to kill him before it ends everything. Win, and the Maw is cleansed and a one-minute ending movie plays, with credits. Skills above level 8 now unlock sooner, so the whole kit arrives by the end of Act III.

**Completed:** Milestone 29 — Act III side quests and Verdance as the hub (not yet playtested). Before the last descent, the Threshold's refugees each have one last errand, one for each hero: lay a fallen Nordveil knight to rest (Vael), recover the Monastery's last scroll from the edge of a chasm (Ryn), find the star that fell into the Reach (Lyra), and get a child's locket back from a grave robber (Silas). Each one pays off with that hero's best accessory and a permanent stat boost. Back in Verdance, now a hub with envoys from all three freed kingdoms, Selavon's archivist has found a merchant with a very wide hat in every age of the chronicles, and would like you to ask around. All of these can be done before or after Vorath, and Verdance has new things to say once the world is saved.

**Completed:** Milestone 30 — Act III art & music. The end of the game has its own sound now: a weary, sparse theme for the Blighted Reach, a heartbeat-and-organ dread for the Blighted Maw, and a driving final battle theme that plays only against Vorath. Vorath himself is drawn by hand, the biggest sprite in the game: a floating hooded titan whose robe is a hole in the world full of stars, crowned with shattered light under a broken golden halo, one hand raising a void orb and the other reaching for the party with the threads of the Unraveling crackling from his fingers. (The regular Act II and III enemies are still recolors of older sprites.)

**Playtest pass (2026-10-24, while Cory was away):** a simulated run of the whole main path from the end of Act I to Vorath (about 90 real battles), plus data, map, save/load and screen checks. Fixed: bosses could be stun-locked (and then never changed phase); the equip screen crashed with 6+ items for a slot; the quest log overflowed; there was no revival item (the Phoenix Feather now); the Elixir was worse than a Hi-Potion (now a full restore); Act III and Vorath were too easy and the end-game skills came too late (rebalanced); the Reach stayed grey after the ending (restored tiles). Details in DECISIONS.md.

**What's next:** Cory is replaying from a new game on the reworked combat (through Lyra's rescue so far), with each session's balance log checked for tuning; then a PR into `main`, then Milestone 31 (the Android APK on the Retroid Pocket 6). Where the finished game differs from the design below, see **As built** right after this section.

**Dungeon generation — decided (2026-08-06).** Approach is **hybrid: fixed anchor rooms, procedurally generated middle**, built as three layers:

1. **Template (hand-authored, one per dungeon)** — room count range, required anchor rooms + ordering constraints, tileset, enemy table, chest count, and tile-level flags for Act II's unique mechanics (frozen chests, fire hazard tiles, flooded corridors). This is where each dungeon keeps its own identity.
2. **Room graph (procedural)** — generates a room graph satisfying the template, then places anchors at required graph positions (entrance at root, captive mid-depth, boss deepest). Done at graph level rather than tile-level BSP because every constraint that matters ("boss far from entrance", "captive before boss", "all rooms reachable") is naturally a graph property.
3. **Tile layout (procedural)** — rooms-and-corridors on a grid. Anchor rooms use hand-designed prefab interiors; filler rooms are generated. No cellular-automata caves — Act I's locations are all buildings (cathedral, monastery, observatory, guild), so rectangular rooms match the aesthetic and are simpler.

**Anchors are just entrance / captive / boss** (plus Frank in the starter dungeon). The gate requirements are *entry* gates on the dungeon door, not internal doors, so gating never constrains layout.

**Determinism is required, not optional** — Milestone 22's suspend save stores mid-dungeon position, so a dungeon must regenerate identically on load. Seed is generated on first entry to a dungeon, persisted in the save (one int per dungeon), and reused forever after, so backtracking finds the same map. A new game rolls new seeds — that's where replayability comes from. Must use a dedicated `RandomNumberGenerator` instance per dungeon, **not** global `randi()`, whose state is advanced by unrelated calls (crit rolls, encounter rolls) and would desync regeneration.

**Split into 13a/13b** (matching the 8a–8d / 20a–20d convention) so dungeon traversal tech is proven against a fixed, hand-built map before generation randomness is layered on top.

**Enemy scaling note — decided 2026-09-29: no level scaling** (difficulty is set by region; see DECISIONS.md). The original note: Cory wanted to discuss whether enemies should scale with the party's level, so the game stays challenging no matter where the player is in the story instead of becoming trivial once over-leveled. He's not sure yet whether it's a good idea for this game or when the right time to design it would be — noted here so it doesn't get lost. Currently `ENCOUNTERS` in Battle.gd has fixed enemy stats with no relationship to player level at all, and the difficulty curve described below (Enemy Design section) is by *region*, not by player level — so this would be a new axis, not an extension of anything already planned.

See [DEV-ENV.md](DEV-ENV.md) for full environment setup guide and verification checklist.

---

## As built — where the game differs from this design doc

The design sections below are the original plan and are kept as written, except where marked. Where the built game went another way (Cory's calls or logged decisions in `DECISIONS.md`):

- **Combat math (2026-11-01 rework):** defense lets a share of each hit through (attack² / (attack + defense)) instead of being subtracted, so armor always helps but never makes anyone immune. Skills deal a multiple of a stat: ATK for Ryn and Silas, INT for Lyra, the average of ATK and INT for Vael (so his sword counts), and healing adds that average too, so skills keep pace with levels and gear. Each area has a difficulty multiplier for its enemies' HP and attack power, Act I rescue bosses grow with the party, and summons never outnumber the party by more than one.
- **Skill unlock levels are compressed** above level 8 (`8 + (old - 8) * 0.55`), then again above 15 (`15 + (x - 15) * 0.4`), so every class has its whole kit by level 18, which the main path reaches at Vorath (the party ends Act II around 14). The skill tables below show the built levels.
- **Vael learns Resurrection** (level 17, 30 MP): revives the fallen ally with the most max HP at half HP (full with the Divine Champion set). Frank and revival items are no longer the only revives.
- **Lyra has no summons.** Ignus/Glacius were never built; so the Cosmic Conduit set became "Lyra's spells cost 25% less MP", and Death's Hand became "Shadowstep +30% damage" (it has no row limit to lift).
- **Silas uses MP.** Ryn's Qi caps at 6.
- **Act III's "Void Sentinel" is the Null Sentinel** (the Observatory's escape warden already has that name).
- **Frank in the Vorath fight acts on his own** after every Vorath turn (Blessing once per fight, Balance's Judgment for about 200, the Final Invoice for 900 under 15% HP) instead of being a menu-controlled 5th member; the battle UI is built for four. His true name is a placeholder until Cory picks one ("Faranoth", `GameManager.FRANK_TRUE_NAME`).
- **Vorath:** 5000 HP before the Blighted Maw's area scaling (12,000 in the fight); phase 2 (from 70%) rotates his immunity every turn (fire, ice, lightning, earth, holy); phase 3 (from 40%) brings Frank in, and the Final Unraveling wipes the party 4 turns after one free round.
- **Bosses can't be stun-locked:** after losing a turn to a stun, a boss shrugs off stuns for its next two turns, and it still changes phase on time.
- **Armor-set looks:** every full set swaps the hero into its own hand-drawn form (24x32 sprite), escalating from Act I (geared up) through Act II (heavier, elemental) to Act III (the full transformation: Vael's winged champion, Ryn's flame-haired ki master, Lyra's star-robed conduit, Silas's horned reaper).
- **Set bonuses stack:** completing a set masters its bonus for good, so a hero keeps every bonus they've earned; their look is the strongest set they've mastered, kept until they master the next one.
- **Items:** a revival item exists, the **Phoenix Feather** (revives the fallen ally with the most max HP at 1/4 HP; Frank, freed kingdoms, the Threshold). The **Elixir fully restores** one ally's HP and MP (it was 120 HP).
- **After the ending** the Reach turns green (a restored tileset) and has no random fights.
- **Random fights:** Act II regions and dungeons have them about a third less often than Act I's (every 20-36 steps on the region maps, 14-26 in the dungeons); Act III's about a fifth less (the Reach every 18-32, the Maw 12-22). A kingdom's region has none at all once it's freed and every quest there, optional ones included, is done. The forest has none after Act I.
- **Optional quests give half the XP** of main-path ones (their gold and items are unchanged), so doing everything doesn't leave the party far over-levelled.
- **The Blighted Maw is reached through a portal** in the Blighted Reach, opened by a three-part Portal Key from three required quests (Cory's idea). The Threshold sits at the Reach's edge.
- **Frank's shop has a fixed stock** (no level-scaled random accessories); kingdom armories and the Threshold sell the higher tiers. After the ending Frank is a faint echo of light who still keeps his stall.
- **Shrines:** Edenmere's and the freed kingdoms' heal once per dungeon trip; the Threshold's is unlimited.
- **Menus and controls:** Start opens the pause menu (Items, Magic, Equip, Formation, Status, Map, Quests, Bestiary, Save, Settings); hold B to run; Select opens Formation (rows swap for free outside battle); Y or M opens the map. Battle has an Auto command (B stops it) and a battle speed in Settings (Milestone 32).
- **Bestiary** (Milestone 34): every enemy in the order you meet them, "???" until fought; each entry shows the monster's battle sprite, HP, how many you've defeated, where it lives, its weaknesses and immunities, and what it does in plain words. Saves from before it fill in what they prove you fought (bosses, hunts, and the enemies of every area you explored).
- **Dialogue has name tags, no portraits.**
- **Suspend save mid-battle** restarts that fight from its beginning rather than resuming mid-turn.
- **Side quests:** Act I seals each dungeon behind two town quests; Act II has one required quest per kingdom plus two optional ones (kingdom blessings); Act III has the portal-key quests plus five optional "last preparations" quests (Milestones 24, 26, 28a, 29).
- **Balance log:** every play session writes a log of battles, damage, XP and quests to `%APPDATA%/Godot/app_userdata/divine_light/balance_logs`. `python tools/balance_report.py` summarises the newest one.
- **Road quests:** once a town has nothing left for you, Frank's stall offers a quest to find the next town (Verdance -> Edenmere, then Nordveil, Duskara, Selavon and the Threshold as each road opens); walking into that town completes it.

---

## Implementation Roadmap

Recommended build order — each milestone is a working, testable slice of the game:

| # | Milestone | Description |
|---|---|---|
| 1 | **Player movement** | Character moves on a tile map — overworld foundation |
| 2 | **Battle transition** | Walking triggers a scene switch from overworld to battle screen |
| 3 | **Basic battle** | 1 character vs 1 enemy, action menu (Attack / Defend / Run) |
| 4 | **Party system** | 4 characters, AGI-based turn order, round-based action selection |
| 5 | **Full action menu** | Skill menu, Item menu, all actions per class |
| 6 | **Status system** | HP/MP bars, KO state, level-up |
| 7 | **Enemy groups + targeting** | Multiple enemies, player selects target |
| 8 | **Class skills** | Implement skill lists starting with Vael, then Ryn, Lyra, Silas |
| 9 | **Items & inventory** | Real inventory data (replaces the hardcoded item-menu stub) — stackable consumables (Potions, Antidotes, Elixirs, Remedies) up to 99 per type, actual use/decrement in battle, status-cure items tying into 8's DoT/status effects |
| 10 | **Combat formula completion** | Close gaps between the design doc's Combat System / Stats tables and what's actually implemented: RES stat (currently missing entirely — magic damage has zero defense-side mitigation), AGI-based crit chance (referenced by several skill descriptions but never built), and a real Run/Escape roll (AGI vs enemy speed, currently always succeeds instantly) |
| 11 | **Formation & rows** | Front/back row system for the party (currently row-independent). Unblocks the row-dependent behavior already scoped out of Tremor (Lyra), Vanish (Silas), Shadow Strike (Silas, front-row only), Ki Blast (Ryn, full damage from back row), and Divine Shield (Vael, same-row only), plus row placement for Lyra's future Summons |
| 12 | **Save / load — core system** | Save file format + serialization for `GameManager` state (party, inventory, formation). Debug-triggerable save/load — a real save-slot UI comes later, in Milestone 22. Buildable now since it only depends on data structures that already exist, not on any in-game trigger |
| 13 | **Dungeon maps** | Split into 13a (tech) and 13b (generation) — see breakdown below. Absorbs what used to be a separate "Random encounters" milestone, since encounters-in-dungeons is inherently dungeon-tech, not its own system, and the overworld half of that was already done back in Milestone 2 |
| 14 | **Boss encounters** | Visible on-screen enemies, multi-phase boss fights — a generic system built here, then used by both Act I's dungeon bosses (20a–20d) and Act II's kingdom bosses (25b–25d) |
| 15 | **Equipment & gear** | Real equipment system — 5 slots per character (Weapon/Armor/Helmet/Gloves/Accessory), class-locked weapons/armor, stat bonuses from gear, Full Set Bonus tracking (3 sets per class, one per act, passive skill upgrades), and an equip UI screen (doesn't exist yet — nothing outside the battle scene currently handles menu input). Deliberately placed after dungeon-map tech (13) exists so loot has somewhere to drop from, and before Act I content so the system is ready when real armor-set loot gets placed in dungeons/shops. Built with placeholder art like everything so far — doesn't wait on 16 |
| 16 | **Current-content art & music pass** | First real (non-placeholder) art/audio pass, covering everything built so far: Player sprite, Overworld tileset, the Cathedral's generated-dungeon tileset (floor/wall/door/captive/boss — the same 5-tile vocabulary `DungeonGenerator` paints with), current enemy sprites (overworld's four + the Cathedral's three placeholder enemies + the Milestone 14 test boss), Battle screen backgrounds/UI frames, and baseline BGM (overworld, battle) + SFX (attack, menu, victory, level-up). **Why here, not one monolithic art pass at the very end:** splits what used to be milestones 15/16 (Sprites & tiles, Music & sound) to mirror content delivery instead — see the Roadmap restructuring section in CLAUDE.md for the full reasoning. **Known tradeoff:** the Cathedral's placeholder enemies and test boss get real art here but may be replaced/renamed once Act I content (20a) delivers the real Fallen Guardian and real enemy roster — accepted deliberately so there's something to actually look at now rather than waiting. **Asset strategy:** source pixel art packs from itch.io or Kenney.nl first, Midjourney/DALL-E for concept generation if needed (prompts written per asset); Suno AI (suno.com) for chiptune/SNES-style BGM, OpenGameArt.org for pre-made free tracks |
| 17 | **UI/UX polish** | **Split 2026-09-29 into 17a (pixel rendering & text — done), 17b (battle-screen layout), 17c (controller: input map, hold-to-repeat, simple B pause menu with Equip, battle shortcuts), 17d (transitions & feedback). Spell & combat VFX split out as their own milestone (now 18).** Original scope: once the current-content art/music pass (16) exists, do a design pass over the UI built so far — HUD composition (party panel, enemy panel, menus), screen transition/animation polish, spacing/readability, controller-nav feel — using real assets to design around instead of placeholder colors. Doesn't need to wait for *every* asset in the whole game to exist first, just enough real material to work with. Explicitly does **not** include Equipment's equip screen (15) or Save/load's slot-picker screen (22) — those are new screens with their own functional scope, built when their milestone comes up |
| 18 | **Spell & combat VFX** | Visual effects for skills, spells and hits across all 4 classes, mostly built in code (tweens, particles, procedural shapes) rather than drawn art. Split out of UI/UX polish (17) on 2026-09-29 since it's bigger than polish; placed right after it so every existing skill has real feedback before Act I content adds more **Split 2026-09-29 into 18a (effect system), 18b (Vael + Ryn), 18c (Lyra + Silas), 18d (status markers + polish).** |
| 19a–19b | **Cutscenes** | A reusable cutscene system, placed before Act I content so every story milestone scripts its own scenes: in-engine scenes FF6-style (sprites walking and emoting over the map, a dialogue box with name tags, fades, camera pans, music cues, driven by a simple step-list script), plus a full-screen pixel "movie" mode. **19a** = the system + movie mode; **19b** = the intro movie (the pixel-art opening before the player wakes up captive). The ending movie was built in 28d. Scenes for each story beat (finding Frank, rescues, bosses, act transitions, liberated kingdoms, the finale) are written in the content milestone where that beat happens |
| 20a–20d | **Act I content** | One per dungeon (mirrors the 8a–8d Class Skills pattern — each is a working, testable slice: dungeon → boss → rescue). See breakdown below |
| 21 | **Act I art & music pass** | Real art/audio for everything Act I added: 4 dungeon tilesets with their own identity, 4 boss sprites (Fallen Guardian, Corrupted Grandmaster, Void Archmage, Shadow Lord), Frank + the 3 rescued party members' sprites/portraits, Verdance + Edenmere town tilesets/NPCs, Act I's real enemy roster, dungeon/boss/town BGM + SFX |
| 22 | **Save / load — triggers & integration** | Wires the Milestone 12 core system to real triggers: manual save at inns (3 slots), auto-save after boss defeats/rescues/region clears, suspend save on app close including mid-dungeon position. Placed here deliberately — none of these triggers exist until Act I's towns, dungeons, and bosses do |
| 23a–23c | **Exploration & loot** | Added 2026-10-16 at Cory's request after playtesting Milestone 22 ("dungeons are kinda boring to walk through", "the overworld needs to be bigger"). **23a** = treasure chests: random loot in wooden chests, each dungeon's captive's Act I armor set in gilded chests (the design doc's "set pieces are found in dungeon chests"), all four Act I set bonuses wired up. **23b** = dungeon twists: dead-end side rooms with the best chests, mimics, chests only Silas can pick, healing springs. **23c** = a ~3x bigger Forest Heartlands overworld with the dungeons spread out, plus overworld chests and hidden clearings |
| 24 | **Act I side quests** | Added 2026-10-16 at Cory's request, **done 2026-10-20**: every dungeon except your starting one is sealed until its two town quests are done (fetch, hunts, errands between Verdance and Edenmere), and the second hands over the key. Quest log in the pause menu, quest markers on the map |
| 25a–25d | **Act II content** | A shared cleansing-transformation system plus one sub-milestone per kingdom. See breakdown below |
| 26 | **Act II side quests** | Added 2026-10-18 at Cory's request: side quests in the three kingdoms, reusing Milestone 24's quest system. A few lead into each kingdom's dungeon before it's cleansed; most reward coming back afterwards, when the towns reopen and new paths unlock, plus errands between the kingdoms. Placed before the Act II art pass so that pass covers quest art too. **Done 2026-10-23** |
| 27 | **Act II art & music pass** (**done 2026-10-23:** 6 tracks + the 3 kingdom bosses hand-placed) | Real art/audio for Act II: 3 dungeon tilesets with their unique mechanics visualized (Frozen Citadel's frozen chests, Sunken Sanctum's fire hazards, Drowned Fortress's flooded corridors), 3 mini-bosses + 3 kingdom bosses (3-phase — may want distinct visuals per phase), each kingdom town's before/after cleansing states, Act II's enemy roster, dungeon/boss/town BGM + SFX |
| 28a–28d | **Act III + Vorath** (split 2026-10-24: 28a the Threshold + portal key, 28b the Blighted Maw, 28c Vorath, 28d the ending; **done 2026-10-24**) | The Blighted Maw, 3-phase final boss + Frank's revelation, and the ending movie (pixel "movie" mode from 19a) |
| 29 | **Act III side quests** (the optional ones + Verdance as the hub; the required key quests moved into 28a) | Added 2026-10-18 at Cory's request: **3 required quests, done in order, that assemble the parts of a key opening the portal into Vorath's dungeon**, plus optional "last preparations" quests from The Threshold (each hero's last errand, the best gear, hints about Frank) for XP, gold, potions and permanent buffs. **Done 2026-10-24** |
| 30 | **Act III art & music pass** (**done 2026-10-24:** 3 tracks + hand-placed Vorath) | Real art/audio for the finale: The Blighted Maw, Vorath's 3-phase final boss (including Void Form), Frank's true-identity reveal, Act III's enemy roster, final dungeon/boss BGM, any ending sequence audio |
| 31 | **Android APK export** | Build and deploy to RP6, test controller input. Moved to the very end on 2026-10-24 (the RP6 is lent out for a few months), so the first build on the device is the whole game. **The only milestone not done** |

### Milestone 13 — Dungeon Maps Breakdown

| # | Sub-milestone | Description |
|---|---|---|
| 13a | Dungeon tech | TileMapLayer dungeon scenes, wall collision, doors/stairs and dungeon↔overworld transitions, extending the overworld's step-triggered encounter system into dungeons, dungeon-specific enemy tables. Built and validated against **one hand-placed Cathedral map** so traversal/collision/encounter bugs are debugged in a map whose layout is fully known, before generation randomness is added |
| 13b | Procedural generation | The three-layer hybrid generator (template → room graph → tile layout) described above, replacing 13a's hand-placed test map. Includes per-dungeon seed generation, persistence into the save file, and deterministic regeneration on load |

### Milestone 20 — Act I Breakdown

| # | Sub-milestone | Description |
|---|---|---|
| 20a | The Cathedral (Vael) | Verdance town (initial state) + starting-class routing foundation, Cathedral dungeon, solo-escape warden variant (used if Vael is the starting class), Fallen Guardian boss, Vael rescue/recruit |
| 20b | The Monastery (Ryn) | Monastery dungeon, solo-escape warden variant (if Ryn is starting class), Corrupted Grandmaster boss, Ryn rescue/recruit |
| 20c | The Observatory (Lyra) | Observatory dungeon, solo-escape warden variant (if Lyra is starting class), Void Archmage boss, Lyra rescue/recruit |
| 20d | The Underground Guild (Silas) | Underground Guild dungeon, solo-escape warden variant (if Silas is starting class), Shadow Lord boss, Silas rescue/recruit, Edenmere town, Act I → Act II transition |

### Milestone 25 — Act II Breakdown

| # | Sub-milestone | Description |
|---|---|---|
| 25a | Cleansing transformation system | Generic 3-layer transformation infrastructure (overworld visuals / town NPC+shop state / gameplay unlocks), built once and shared by all 3 kingdoms rather than built ad hoc three times |
| 25b | Nordveil (Tundra) | Frozen Citadel dungeon (frozen-chest fire-thaw mechanic), Frost Warden mini-boss, Frozen Sovereign 3-phase boss, Nordveil before/after cleansing |
| 25c | Duskara (Desert) | Sunken Sanctum dungeon (fire hazard tiles), Blazing Sentinel mini-boss, Burning Tyrant 3-phase boss, Duskara before/after cleansing |
| 25d | Selavon (Coastal) | Drowned Fortress dungeon (flooded corridors), Admiral's First Mate mini-boss, Drowned Admiral 3-phase boss, Selavon before/after cleansing |

---

## Project Structure (Godot)

Recommended folder layout inside the Godot project:

The original recommendation was a little different (a `classes/` folder, `data/enemies/`); the actual layout of `divine-light/` today:

```
divine-light/
├── scenes/
│   ├── battle/          # Battle.tscn
│   ├── dungeon/         # one scene per dungeon (4 Act I, 3 Act II, the Blighted Maw)
│   ├── equip/           # the equip screen
│   ├── menu/            # pause menu
│   ├── overworld/       # region maps: Forest Heartlands, Tundra, Desert, Coast, Reach
│   ├── player/          # Player.tscn, instanced by every map
│   ├── title/           # title screen, class select
│   └── town/            # Verdance, Edenmere, Nordveil, Duskara, Selavon, Threshold
├── scripts/
│   ├── battle/          # Battle, Combatant, EnemyData (stats/kits/encounters), BattleFx, FxRecipes
│   ├── cutscene/        # scene-script parser, Act I finale, kingdom victories, ending movie
│   ├── dungeon/         # Dungeon controller, DungeonGenerator
│   ├── equip/, menu/    # equip, pause, map, quest log, save, shop screens
│   ├── overworld/       # Region base + one script per region
│   ├── player/          # Player
│   ├── systems/         # GameManager, ActOne, Kingdoms, Quests, Loot, Equipment, SetLooks, Cutscene, Music, Sfx, Transition, ...
│   ├── title/, town/, ui/
├── assets/              # sprites, tilesets, ui, audio, fonts, movie, shaders; generators in each source/ folder
└── data/cutscenes/      # .scene scripts (plain text)
```

(`scenes/dungeons/`, `scenes/ui/` and `scripts/classes/` are empty leftovers from the original layout.)

---

## Platform & Technical Stack

| Property | Value |
|---|---|
| **Target Device** | Retroid Pocket 6 (Android 13, Snapdragon 8 Gen 2, 120Hz AMOLED) |
| **Engine** | Godot 4 (Standard Edition / GDScript) |
| **Build Target** | Android API 33+ (APK) |
| **IDE** | Visual Studio Code + Godot Tools extension |
| **Orientation** | Full landscape (SNES-style, 16:9) |
| **Visual Style** | 2D pixel art, top-down tile exploration + separate side-view battle screen |
| **Inspiration** | Original Final Fantasy (NES/SNES/GBA era) |
| **UI font** | [m5x7](https://managore.itch.io/m5x7) by Daniel Linssen, CC0 (credit appreciated, given here) |

---

## World

**Name:** Valdris
A single large continent of classic high-fantasy biomes — forests, mountains, tundra, desert, and coastline. The Unraveling corrupts regions into grey wastelands. Cleansing a region restores it to its natural environment.

**The Unraveling**
A cosmic sickness deliberately weaponized by Vorath to destroy the cycle of rebirth. Corrupts all newly awakened entities, turning them evil. Visually transforms healthy land into lifeless wasteland.

**The Architect — Vorath**
The primary antagonist. A corrupted entity from a previous cycle of rebirth — so powerful it refused to return to the cycle and turned against it out of spite. Now wields The Unraveling as a weapon to unmake the world entirely.

### World Map

```
           [ Tundra Kingdom ]          <- Act II, Kingdom 1
                   |
       [ Forest Heartlands ]           <- Act I (starting region)
       /                    \
[ Desert Kingdom ]    [ Coastal Kingdom ]   <- Act II, Kingdoms 2 & 3
          \                  /
           [  The Blighted Maw  ]      <- Act III, Vorath's domain
```

### Cleansing Transformation
When a dungeon boss is defeated, the region transforms across three layers:
1. **Overworld:** Region tiles change from grey wasteland to natural biome visuals
2. **Towns:** NPCs return, music brightens, new shops/services open (rewards revisiting)
3. **Gameplay:** Restored regions unlock new paths and previously inaccessible items

---

## Narrative — Three Acts

**Core Premise:** Supernatural entities are cyclically reborn into Valdris embodying character classes — the mechanism that preserves cosmic balance. Vorath is deliberately corrupting this cycle using The Unraveling, causing every newly awakened entity to turn evil. Only four pure entities remain in the current cycle.

### Act I — The Gathering *(Forest Heartlands)*
The player chooses their class and awakens alone inside their class dungeon — captured by Vorath's corrupted forces. A fellow captive named Frank is found deeper in the dungeon. Together they fight toward the exit, culminating in a solo boss fight against a corrupted dungeon warden — a fight the player survives only because Frank intervenes. After escaping, Frank reveals what he knows: three other uncorrupted souls are imprisoned across the Forest Heartlands. He directs the player toward the first rescue. Each dungeon cleared adds a party member until all four are assembled.

### Act II — The Purge *(Tundra, Desert, Coastal Kingdoms)*
Travel across Valdris's three corrupted kingdoms. Defeat the corrupted elite classes holding each kingdom captive and liberate the towns. Each kingdom has one major dungeon and one town that transforms upon cleansing.

### Act III — The Source *(The Blighted Maw)*
Descend into The Blighted Maw — the epicenter of The Unraveling and Vorath's domain. Destroy Vorath to permanently restore the cycle of rebirth and return balance to Valdris.

---

## Characters

### The Party

All four party members are pure entities — one is the player's chosen class, the other three are rescued from Act I dungeons.

| Class | Name | Role | Primary Stats |
|---|---|---|---|
| **Templar** | Vael | Frontline tank, party buffer, minor healer | High HP, High Defense |
| **Martial Artist** | Ryn | Primary healer, physical striker, disabler | High STR, High AGI |
| **Invoker** | Lyra | Elemental magic, dynamic spellkit | High INT, High MP |
| **Assassin** | Silas | Agility striker, status debuffer | High AGI, High Crit |

### Utility NPC

**Frank** — First encountered as a fellow captive in the player's starter dungeon. Provides shop, healing, disease-curing, and revival services throughout the rest of the game.

Frank's merchant persona is a mask. His true identity — an ancient entity from a previous cycle who, unlike Vorath, chose to fight for balance rather than ruin — is concealed until the final confrontation. He has quietly guided the party since the moment they met. His real name is never spoken until the Vorath battle. In Phase 3 he drops the mask entirely, joins the fight as a 5th party member, and deploys power he has never once revealed.

Frank and revival consumables are the only resurrection sources in the game — no party member has a revive skill. *(As built: Vael learns Resurrection late in Act III, Cory's call; the revival consumable is the Phoenix Feather.)*

### The Antagonist

**Vorath — The Architect**
Ancient. Once one of the four pure entities of a previous cycle. Refused rebirth at the peak of its power and turned its full force against the cycle itself. Now exists outside the natural order, orchestrating The Unraveling from the depths of The Blighted Maw.

---

## Class Mechanics

### Vael — The Templar
- **Role:** Frontline tank, party buffer, minor healer
- **Resource:** MP (traditional)
- **Unique Trait:** Holy/divine magic that damages corrupted enemies, buffs allies, and provides minor healing as a backup
- **Playstyle:** Protective anchor — draws enemy focus via Taunt, raises party DEF and STR through buffs, and provides clutch minor heals or status cleansing when Ryn can't

### Ryn — The Martial Artist
- **Role:** Primary healer, physical striker, disabler
- **Resource:** Qi (replaces MP)
- **Unique Mechanic — Qi System:** Basic attacks generate Qi (1 per hit, 6 pip max). Qi can be spent on damage skills, healing skills, or disable skills — the player decides every turn. This creates constant tension: spend Qi to end the fight faster, or hold it for healing.
- **Playstyle:** Combat-sustained healer — Ryn must stay in the fight and keep attacking to fuel the party's healing. Disable skills (stun, AGI reduction) are available but secondary to the damage/heal decision.

### Lyra — The Invoker
- **Role:** Versatile backline elemental mage
- **Resource:** MP
- **Unique Mechanic — Elemental Stance:** At the start of Lyra's turn, she declares an element (Fire, Ice, Lightning, etc.). Her available spell list changes based on the active stance. Switching elements costs her action for that turn — committing to an element is the core tactical decision.
- **Playstyle:** High flexibility and damage ceiling; requires reading enemy weaknesses to maximize output

### Silas — The Assassin
- **Role:** Agility-based striker and debuffer
- **Resource:** MP
- **Unique Trait:** Highest AGI in the party — usually acts first each round. Specializes in status effects (poison, bleeding, stun) that compound over time.
- **Playstyle:** Set up debuffs early, let damage-over-time effects compound while the rest of the party follows up

---

## Act I — Dungeon Structure

The player wakes up alone inside their class dungeon. Three others are held in the remaining dungeons. The order you visit them is determined by which gates you can unlock with the party members you already have.

### The Solo Opening — Captive Start

The game begins with the player already inside their class dungeon, captured by Vorath's forces. Partway through the escape, they find Frank — also a captive — and free him. The dungeon ends with a solo boss fight against a corrupted warden placed to prevent escape.

**Frank's role in the escape boss fight:**
Frank improvises with what he has left in his pack. He intervenes twice:
1. **At the start of the fight** — hurls a blinding vial at the warden, weakening it for the opening rounds
2. **When the player's HP drops critically low** — throws a healing potion, keeping them in the fight

After the warden falls and the player escapes, Frank explains the situation: three other uncorrupted souls are imprisoned nearby, and they must all be found. He directs the player toward the first rescue dungeon.

**Escape warden (solo boss — tuned for Level 1 solo play):**
| Class Dungeon | Warden Concept |
|---|---|
| The Cathedral | Fallen doorkeeper — armored and slow but punishes mistakes |
| The Monastery | Corrupted sparring master — fast, multi-hit, teaches parry timing |
| The Observatory | Void sentinel — spell-casting warden, exploitable by Lyra's INT |
| The Underground Guild | Corrupted enforcer — dirty fighting, early status effect introduction |

---

### Dungeon Order by Starting Class

The three remaining dungeons are visited in an order where each gate requirement is already met. The player's starter dungeon is bypassed — they escape from inside. Each rescue unlocks the next gate.

| Start | Dungeon 1 (Solo escape) | Dungeon 2 | Dungeon 3 | Dungeon 4 |
|---|---|---|---|---|
| **Vael** | The Cathedral | The Monastery *(Holy = Vael ✓)* | The Observatory *(Physical = Ryn ✓)* | The Underground Guild *(Arcane = Lyra ✓)* |
| **Ryn** | The Monastery | The Observatory *(Physical = Ryn ✓)* | The Underground Guild *(Arcane = Lyra ✓)* | The Cathedral *(no gate)* |
| **Lyra** | The Observatory | The Underground Guild *(Arcane = Lyra ✓)* | The Cathedral *(no gate)* | The Monastery *(Holy = Vael ✓)* |
| **Silas** | The Underground Guild | The Cathedral *(no gate)* | The Monastery *(Holy = Vael ✓)* | The Observatory *(Physical = Ryn ✓)* |

### Gate Requirements (Rescue Dungeons)

| Location | Captive | Gate to Enter |
|---|---|---|
| **The Cathedral** | Vael (Templar) | None |
| **The Monastery** | Ryn (Martial Artist) | Holy power — Vael in party or player IS Vael |
| **The Observatory** | Lyra (Invoker) | Physical strength — Ryn in party or player IS Ryn |
| **The Underground Guild** | Silas (Assassin) | Arcane knowledge — Lyra in party or player IS Lyra |

---

## World Scale

| Category | Count |
|---|---|
| Towns | 4–6 |
| Dungeons | 6–8 (4 Act I + 2–3 Act II + 1 Act III) |

---

## Combat System

### Core Rules

| Element | Decision |
|---|---|
| **Turn Order** | Speed-based — AGI stat determines action sequence each round, mixed with enemy speeds |
| **Action Selection** | Round-based — player selects all four party members' actions upfront, then everything executes in AGI order |
| **Encounters** | Random encounters for standard enemies / Visible on-screen enemies for mini-bosses and main bosses |
| **Formation** | Front row / Back row |
| **Targeting** | Player manually selects target per action |
| **Escape** | Available during random encounters / Blocked during boss fights |
| **Enemy Groups** | Multiple enemies per standard battle / Single enemy with multiple phases for bosses |

### Formation — Front / Back Row

**Default Assignments**
- Front row: Vael, Ryn
- Back row: Lyra, Silas

**Rules**
- Front row: Full melee damage dealt and received
- Back row: Reduced melee damage taken; melee attacks deal reduced damage from back row; magic and ranged abilities unaffected
- **Outside battle:** Formation can be swapped freely via the Formation menu
- **Inside battle:** Swapping rows costs the character their action for that round

### Row-Based Skill Interactions

Certain skills are designed around row position, giving players tactical reasons to move characters out of their default rows:

| Character | Skill | Row Mechanic |
|---|---|---|
| **Silas** | *Shadow Strike* | Only usable from front row — high single-target damage, breaks Silas's back-row safety for big payoff |
| **Silas** | *Vanish* | Moves Silas from front to back row as part of the effect — escape route after Shadow Strike |
| **Lyra** | *Earth Stance — Tremor* | Front row: close-range earth smash on one enemy / Back row: AoE tremor hitting all enemies at reduced damage |
| **Ryn** | *Ki Blast* | Qi-spending ranged finisher usable from back row — deals damage while protected when HP is low |
| **Vael** | *Divine Shield* | Protects all characters sharing the same row — placement determines who benefits |

### Action Menu

Each character has the same menu structure; the Skill option is class-specific:

| Action | Effect |
|---|---|
| **Attack** | Standard physical attack on selected target |
| **Skill** | Opens class-specific ability list (Holy Magic / Qi Moves / Elemental Spells / Assassin Skills) |
| **Item** | Use a consumable from inventory |
| **Defend** | Reduce incoming damage this round, skip offensive action |
| **Run** | Attempt to flee — success tied to party AGI vs enemy speed. Blocked in boss fights |

### Lyra — Summon Ability

*(Not built: Lyra has no summons in the game.)*

A high-tier skill for Lyra. When activated:
1. Lyra declares a **Summon** instead of an elemental stance
2. A powerful elemental creature appears as a temporary front-row combatant
3. Lyra shifts to back row and channels — the summon fights independently for 2–3 rounds
4. High MP cost — a "big moment" ability reserved for difficult fights

---

## Class Skill Lists

*Levels below are the built ones (compressed in 28a and again in the 2026-10-24 playtest pass; the original plan ran to level 35). The level cap is still 35.*

### Status Effects

| Status | Effect | Duration | Cure |
|---|---|---|---|
| **Poison** | Moderate damage per round | 3 rounds | Antidote items or Vael's Mend / Purify |
| **Bleed** | High damage per round | 4 rounds | Vael's Purify only — antidotes cannot cure it |
| **Stun** | Enemy skips their next turn | 1 turn | None — expires naturally |
| **Freeze** | Enemy skips their next turn | 1 turn | None — applied by Lyra's Ice stance |
| **Paralysis** | Enemy skips their next turn | 1 turn | None — applied by Lyra's Lightning stance |
| **Burn** | Moderate damage per round | 3 rounds | Applied by Lyra's Inferno |

---

### Vael — The Templar

| Level | Skill | MP Cost | Effect |
|---|---|---|---|
| 1 | **Holy Light** | Low | Restore minor HP to one ally |
| 4 | **Smite** | Low | Holy damage to one enemy — bonus damage vs. corrupted enemies |
| 7 | **Guard** | Low | Reduce incoming damage to one ally for 2 rounds |
| 9 | **Taunt** | Low | Force all enemies to target Vael for 1 round |
| 11 | **Fortify** | Medium | Raise DEF for all allies for 2 rounds |
| 13 | **Divine Strike** | Medium | Strong holy damage + chance to stun corrupted enemies |
| 15 | **Divine Shield** | Medium | Reduce damage taken by all allies in Vael's row for 2 rounds |
| 15 | **Battle Hymn** | Medium | Raise STR for all allies for 2 rounds |
| 16 | **Consecrate** | High | Holy damage to all enemies — bonus damage vs. corrupted |
| 17 | **Sanctuary** | Medium | Nullify the next attack targeting one ally entirely |
| 17 | **Purify** | Low | Remove all status effects from one ally |
| 17 | **Resurrection** | 30 MP | Revive the fallen ally with the most max HP at 50% HP (full with Divine Champion). *Added in 28b* |
| 18 | **Divine Wrath** | Very High | Massive holy damage to one enemy — guaranteed stun vs. corrupted |

---

### Ryn — The Martial Artist

Qi capacity: 6 pips max. Each basic Attack generates 1 Qi. Qi can be spent on damage, healing, or disable skills — the player chooses each turn.

| Level | Skill | Qi Cost | Type | Effect |
|---|---|---|---|---|
| 1 | **Iron Fist** | 1 Qi | Damage | Enhanced single-target strike, stronger than a basic attack |
| 4 | **Vital Touch** | 2 Qi | Healing | Restore HP to one ally |
| 7 | **Sweep** | 2 Qi | Damage | Spinning low kick — hits all front-row enemies |
| 9 | **Pressure Point** | 2 Qi | Disable | Strike targeting a vital point — inflicts stun |
| 11 | **Ki Burst** | 3 Qi | Damage | Concentrated ki energy — ignores a portion of enemy defense |
| 13 | **Ki Blast** | 3 Qi | Damage | Ranged ki projectile — full damage usable from back row |
| 15 | **Mending Flow** | 4 Qi | Healing | Restore significant HP to one ally |
| 15 | **Storm Flurry** | 4 Qi | Damage | Rapid strikes — hits one target 3 times in succession |
| 16 | **Crippling Strike** | 4 Qi | Disable | Heavy strike — lowers enemy AGI significantly for 2 rounds |
| 17 | **Dragon's Maw** | 5 Qi | Damage | Devastating single-target strike — high damage |
| 17 | **Healing Wave** | 5 Qi | Healing | Channel inner energy — restore HP to all allies |
| 18 | **Rising Dragon** | 6 Qi | Ultimate | Massive single-target damage + guaranteed stun |

---

### Lyra — The Invoker

Lyra's skills are organized by elemental stance. On her turn she either casts a spell from her current stance, or switches to a different stance (switching costs her action — no spell that turn). She starts each battle in her last used stance (default: Fire).

**Fire Stance** — Single-target damage, burn DoT

| Level | Skill | MP Cost | Effect |
|---|---|---|---|
| 1 | **Ember** | Low | Fire damage to one enemy |
| 8 | **Flare** | Medium | Strong fire damage to one enemy |
| 16 | **Inferno** | High | Massive fire damage to one enemy + burn for 3 rounds |

**Ice Stance** — Damage + speed and control debuffs

| Level | Skill | MP Cost | Effect |
|---|---|---|---|
| 4 | **Frost** | Low | Ice damage to one enemy + lower their AGI for 1 round |
| 11 | **Blizzard** | Medium | Ice damage to one enemy + chance to freeze (skip their next turn) |
| 17 | **Glacier** | High | Ice damage to all enemies + freeze chance on each |

**Lightning Stance** — Multi-target damage, paralysis

| Level | Skill | MP Cost | Effect |
|---|---|---|---|
| 6 | **Spark** | Low | Lightning damage to one enemy |
| 14 | **Bolt** | Medium | Lightning damage to all enemies |
| 17 | **Thunderstrike** | High | Massive lightning damage to one enemy + guaranteed paralysis |

**Earth Stance** — AoE damage, defense reduction, row-dependent

| Level | Skill | MP Cost | Effect |
|---|---|---|---|
| 9 | **Tremor** | Medium | Front row: heavy earth smash on one enemy / Back row: AoE tremor hitting all enemies at reduced damage |
| 15 | **Quake** | High | AoE earth damage to all enemies + lower defense on all for 2 rounds |

**Summons** — Stance-independent, activated on any turn regardless of current stance *(not built)*

| Level | Skill | MP Cost | Effect |
|---|---|---|---|
| 26 | **Summon: Ignus** | Very High | Fire elemental appears in front row for 2 rounds — Lyra shifts to back row to channel. Ignus attacks all enemies each round. |
| 35 | **Summon: Glacius** | Very High | Ice elemental appears in front row for 2 rounds — Lyra shifts to back row. Glacius hits all enemies and slows their AGI for the remainder of the battle. |

---

### Silas — The Assassin

| Level | Skill | MP Cost | Effect |
|---|---|---|---|
| 1 | **Quick Strike** | Low | Fast physical attack with high crit chance |
| 4 | **Envenom** | Low | Apply poison to one enemy — moderate damage for 3 rounds |
| 7 | **Shadow Strike** | Medium | Front row only — high single-target damage |
| 9 | **Vanish** | Low | Move Silas from front to back row + increase evasion this round |
| 11 | **Lacerate** | Medium | Apply bleed to one enemy — high damage for 4 rounds, cannot be cured by antidotes |
| 12 | **Smoke Bomb** | Medium | Lower all enemies' accuracy for 2 rounds |
| 14 | **Expose** | Low | Lower one enemy's defense — entire party deals bonus damage to them |
| 15 | **Garrote** | Medium | Inflict stun on one enemy — guaranteed on non-boss enemies |
| 16 | **Flurry** | Medium | 4 rapid strikes on one target — each hit rolls for crit independently |
| 17 | **Toxic Cloud** | High | Apply poison to all enemies simultaneously |
| 17 | **Death Mark** | High | Mark one enemy — they take increased damage from all sources for 3 rounds |
| 18 | **Shadowstep** | Very High | Silas's ultimate — massive single-target damage + applies poison, bleed, and stun simultaneously |

---

## Leveling & Stat Progression

### Stats

| Stat | Affects |
|---|---|
| **HP** | Hit points — reaching 0 means KO |
| **MP** | Magic resource for Vael, Lyra, Silas |
| **STR** | Physical attack damage — basic attacks and physical skills |
| **DEF** | Physical defense — reduces incoming physical damage |
| **INT** | Magic power — spell damage and healing output |
| **RES** | Magic resistance — reduces incoming spell and elemental damage |
| **AGI** | Turn order speed + critical hit chance |

Ryn uses **Qi** instead of MP. Qi cap is fixed at 6 pips and does not scale with levels — only the power behind Qi-spending skills scales with STR.

---

### Class Stat Priorities

| Stat | Vael | Ryn | Lyra | Silas |
|---|---|---|---|---|
| **HP** | ★★★★★ | ★★★★ | ★★ | ★★★ |
| **MP** | ★★★ | — | ★★★★★ | ★★★ |
| **STR** | ★★★ | ★★★★★ | ★ | ★★★★ |
| **DEF** | ★★★★★ | ★★★ | ★ | ★★ |
| **INT** | ★★★ | ★ | ★★★★★ | ★ |
| **RES** | ★★★★ | ★★ | ★★★ | ★★ |
| **AGI** | ★★ | ★★★★ | ★★★ | ★★★★★ |

---

### Growth System

**Fixed gains per level per class** — no random stat rolls. Every level up is predictable and consistent. Easier to balance, truer to the retro SNES feel.

| Stat | Vael | Ryn | Lyra | Silas |
|---|---|---|---|---|
| **HP** | +25 | +17 | +11 | +14 |
| **MP** | +8 | — | +15 | +9 |
| **STR** | +3 | +6 | +1 | +4 |
| **DEF** | +4 | +2 | +1 | +2 |
| **INT** | +3 | +1 | +7 | +1 |
| **RES** | +3 | +2 | +3 | +2 |
| **AGI** | +2 | +4 | +3 | +5 |

---

### XP System

- **Shared XP:** All four party members gain equal XP from every battle, including KO'd members
- **Curve shape:** Smooth exponential — early levels come quickly, later levels slow down
- **Boss XP:** Significantly higher than standard encounters — a boss fight should always push the party at least one level
- **Level up:** Triggers immediately after the battle that crosses the threshold

---

### Stat Benchmarks

**Level 1 — Starting Stats**

| Stat | Vael | Ryn | Lyra | Silas |
|---|---|---|---|---|
| **HP** | 150 | 100 | 70 | 90 |
| **MP** | 30 | — | 50 | 30 |
| **STR** | 10 | 14 | 5 | 12 |
| **DEF** | 12 | 8 | 4 | 7 |
| **INT** | 8 | 3 | 15 | 4 |
| **RES** | 8 | 5 | 8 | 5 |
| **AGI** | 6 | 10 | 8 | 14 |

**Level 35 — Target Stats (base, before equipment)**

| Stat | Vael | Ryn | Lyra | Silas |
|---|---|---|---|---|
| **HP** | ~1025 | ~695 | ~455 | ~580 |
| **MP** | ~310 | — | ~575 | ~345 |
| **STR** | ~115 | ~224 | ~40 | ~152 |
| **DEF** | ~152 | ~78 | ~39 | ~77 |
| **INT** | ~113 | ~38 | ~260 | ~39 |
| **RES** | ~113 | ~75 | ~113 | ~75 |
| **AGI** | ~76 | ~150 | ~113 | ~189 |

---

## Equipment & Inventory

### Equipment Slots

Each character has five equipment slots: **Weapon · Armor · Helmet · Gloves · Accessory**

---

### Class Restrictions

Weapons and armor are class-locked. Accessories are universal — no class restriction.

| Class | Weapon Type | Armor Style |
|---|---|---|
| **Vael** | Swords / Maces / Holy Relics | Heavy plate, heavy helmets, heavy gauntlets |
| **Ryn** | Fist Weapons / Claws | Monk wraps / martial robes (light, STR-focused) |
| **Lyra** | Staves / Orbs / Tomes | Robes, circlets, scholar's gloves (INT/RES focused) |
| **Silas** | Daggers / Blades | Light leather, hoods, fingerless gloves (AGI focused) |

---

### Full Set Bonus

Each class has **3 armor sets** — one per act. Collecting all 4 armor pieces from the same set (Armor + Helmet + Gloves + one set-specific piece) unlocks a **passive skill upgrade**. Weapons upgrade independently and are not part of sets. Set pieces are found in dungeon chests and town shops — not random drops.

**Vael — Templar Sets**

| Set | Act | Bonus |
|---|---|---|
| **Holy Guardian Set** | I | All buff skills last 1 extra round |
| **Sacred Aegis Set** | II | Divine Shield now protects the entire party instead of same-row only |
| **Divine Champion Set** | III | Resurrection revives the target at full HP instead of 50% |

**Ryn — Martial Artist Sets**

| Set | Act | Bonus |
|---|---|---|
| **Iron Monk Set** | I | Basic attacks generate +1 extra Qi per hit |
| **Storm Dragon Set** | II | Vital Touch and Mending Flow restore +30% more HP |
| **Rising Force Set** | III | Rising Dragon costs 4 Qi instead of 6 |

**Lyra — Invoker Sets**

| Set | Act | Bonus |
|---|---|---|
| **Arcane Scholar Set** | I | Switching elemental stance no longer costs Lyra her turn action |
| **Elemental Weave Set** | II | Tremor's back-row AoE version now deals full damage instead of reduced |
| **Cosmic Conduit Set** | III | ~~Summoned creatures last 3 rounds instead of 2~~ *As built:* Lyra's spells cost 25% less MP (no summons exist) |

**Silas — Assassin Sets**

| Set | Act | Bonus |
|---|---|---|
| **Shadow Walker Set** | I | Vanish also makes Silas untargetable for 1 round |
| **Venom Weave Set** | II | Poison lasts 5 rounds instead of 3 |
| **Death's Hand Set** | III | ~~Shadowstep can be used from back row~~ *As built:* Shadowstep deals +30% damage (it has no row limit) |

---

### Inventory

| Category | Limit | Notes |
|---|---|---|
| **Consumables** | 99 per item type | Potions, antidotes, elixirs, etc. |
| **Equipment** | Unlimited | All found and purchased gear kept in inventory |
| **Key Items** | Unlimited | Story items, dungeon keys — cannot be discarded |

---

### Frank's Stock

Frank provides consumables, healing, disease curing, revival, and basic equipment throughout the game. Revival (resurrection) is only available through Frank or revival consumables — no party member has a revive skill *(as built: plus Vael's Resurrection, late in Act III)*.

**Accessory Stock (level-scaled)** *(not built: Frank keeps a fixed stock; the kingdom armories and the Threshold carry the higher tiers)*
- **Below level 11 (Act I):** Frank sells fixed consumables and standard equipment only
- **Level 11+ (Act II onward):** Frank carries a randomly generated stock of 3–4 accessories scaled to the party's current level
- Frank's accessory stock **refreshes after each dungeon is cleared**
- This keeps Frank worth visiting throughout the entire game, not just early on

---

## Enemy Design

### Standard Enemies — By Region

**Design philosophy:** Early enemies teach combat basics. Mid-game enemies introduce elemental weaknesses and status effects. Late-game enemies have resistances, complex behaviors, and punish passive play.

**Forest Heartlands (Act I overworld)**

| Enemy | Role | Notable Behavior |
|---|---|---|
| **Blighted Wolf** | Fast physical attacker | Attacks twice per round — high AGI, low HP |
| **Hollow Archer** | Ranged harasser | Preferentially targets back row |
| **Shade Wisp** | Status applier | Low HP, high RES — applies poison, teaches that magic isn't always the answer |
| **Corrupted Farmer** | Slow bruiser | High HP and STR, low AGI — acts last but hits very hard |

**The Cathedral (Act I dungeon 1)**

| Enemy | Role | Notable Behavior |
|---|---|---|
| **Fallen Priest** | Debuffer | Lowers party DEF each round — priority kill target |
| **Cursed Paladin** | Tank | High DEF, can stun — teaches the value of magic over physical |
| **Shadow Acolyte** | Buffer | Buffs allies each round — always spawns supporting others |

**The Monastery (Act I dungeon 2)**

| Enemy | Role | Notable Behavior |
|---|---|---|
| **Corrupted Monk** | Multi-hit striker | Hits 2–3 times per round at moderate damage |
| **Berserk Warrior** | Wild attacker | Attacks randomly — may hit own allies |
| **Iron Sentinel** | Armored wall | Extremely high DEF, slow — requires magic or INT-ignoring skills |

**The Observatory (Act I dungeon 3)**

| Enemy | Role | Notable Behavior |
|---|---|---|
| **Void Mage** | Elemental caster | Rotates through elements — teaches players to watch for patterns |
| **Astral Familiar** | Fast status applier | Very high AGI, applies random status effects |
| **Corrupted Scholar** | Silencer | Silences one party member per round (blocks skill use for 1 turn) |

**The Underground Guild (Act I dungeon 4)**

| Enemy | Role | Notable Behavior |
|---|---|---|
| **Shadow Thief** | Item stealer | High AGI — can steal consumables from inventory |
| **Venomous Cutthroat** | DoT applier | Applies poison and bleed in a single turn |
| **Hired Muscle** | Bruiser | High HP and STR, slow — soaks damage while others attack |

**Tundra Kingdom (Act II)**

| Enemy | Role | Notable Behavior |
|---|---|---|
| **Frost Wraith** | Ice caster | Casts group slow (lowers AGI), teaches the value of RES |
| **Corrupted Knight** | Tank | High DEF — requires Expose or Quake to crack open |
| **Tundra Troll** | Front-row predator | Exclusively targets front-row characters |
| **Blizzard Hawk** | Back-row harasser | High AGI, targets Lyra and Silas specifically |

**Desert Kingdom (Act II)**

| Enemy | Role | Notable Behavior |
|---|---|---|
| **Sand Viper** | Poison specialist | High AGI, applies poison on every hit |
| **Dust Golem** | Earth immune | Immune to Earth — forces Lyra to switch stances |
| **Scorched Mage** | Fire AoE | Burns all front-row characters each round |
| **Dune Marauder** | Item thief | Can steal equipment as well as consumables |

**Coastal Kingdom (Act II)**

| Enemy | Role | Notable Behavior |
|---|---|---|
| **Sea Specter** | Lightning caster | Paralysis chance on every spell |
| **Coral Brute** | Physical wall | High HP and DEF, immune to water |
| **Tidal Witch** | Enemy healer | Heals allies each round — must be killed first |
| **Storm Gull** | Random harasser | Hits a random party member twice per round |

**The Blighted Maw (Act III)**

| Enemy | Role | Notable Behavior |
|---|---|---|
| **Null Sentinel** *(the doc's "Void Sentinel", renamed: the Observatory warden has that name)* | Elemental resistant | Resists two random elements per battle — forces Lyra to adapt |
| **Unraveled Soul** | Mimic | Uses corrupted versions of the party's own skills |
| **Entropy Shade** | Resource drain | Drains MP or Qi from one party member per round |
| **Architect's Thrall** | Elite | Mini-boss tier — appears alone or in pairs, multiple phases |

---

### Act I Dungeon Bosses

All Act I bosses are visible on-screen at the dungeon's end. Two-phase fights.

**The Fallen Guardian** *(Cathedral — holds Vael)*
A corrupted holy knight wreathed in dark divine energy.
- Phase 1: Heavy physical attacks + periodically buffs own DEF
- Phase 2: Uses corrupted holy magic — dark versions of Vael's own spells
- Weakness: Holy damage (Vael's Smite and Divine Strike deal bonus damage)
- Teaching moment: Introduces boss weaknesses and Vael as an offensive tool

**The Corrupted Grandmaster** *(Monastery — holds Ryn)*
Ryn's discipline twisted into violent unpredictability.
- Phase 1: High-speed multi-hit physical attacks, acts multiple times per round
- Phase 2: Gains a counter stance — automatically counter-attacks every physical attack
- Weakness: Magic attacks — cannot counter spells
- Teaching moment: Introduces the concept of switching between physical and magical pressure

**The Void Archmage** *(Observatory — holds Lyra)*
A brilliant mage consumed by void energy.
- Phase 1: Rotates through elemental attacks each round
- Phase 2: Absorbs one random element and becomes immune to it — forces Lyra to switch stances mid-fight
- Weakness: Earth
- Teaching moment: Definitive introduction to Lyra's stance-switching as reactive play

**The Shadow Lord** *(Underground Guild — holds Silas)*
Master of the corrupted guild, calculating and dangerous.
- Phase 1: Multi-hit physical attacks + applies random status effects to party members
- Phase 2: Summons 2 Shadow Thieves — must manage adds while fighting the boss
- Weakness: Holy damage
- Teaching moment: First multi-target priority fight — kill adds or burn the boss

---

### Act II Kingdom Bosses

Three-phase fights. Each is a corrupted elite class archetype distinct from the party.

**The Frozen Sovereign** *(Tundra Kingdom)*
A corrupted warlord class — heavy armor, ice-infused brutality.
- Phase 1: Ice-physical hybrid attacks, can freeze individual party members
- Phase 2: Summons 2 corrupted ice knights + AoE blizzard damages all each round
- Phase 3: Absorbs the ice knights — massive stat boost, berserk physical + ice combo attacks
- Weakness: Fire (Lyra), Holy (Vael)

**The Burning Tyrant** *(Desert Kingdom)*
A corrupted sorcerer class — elemental mastery turned to pure destruction.
- Phase 1: Fire spells + physical strikes, applies burn
- Phase 2: Sets the arena ablaze — all party members take damage each round
- Phase 3: Switches to ice and lightning, rapidly alternating — Lyra must keep up
- Weakness: Ice (Lyra), Ryn's Ki Blast from back row

**The Drowned Admiral** *(Coastal Kingdom)*
A corrupted commander class — tactical, summons minions, controls the battlefield.
- Phase 1: Lightning attacks + paralysis chance
- Phase 2: Summons Sea Specters + storm aura deals lightning damage to all each round
- Phase 3: Charges a massive lightning strike over 2 rounds — players must use Vael's Sanctuary or Defend to survive
- Weakness: Earth (Lyra's Tremor / Quake), Ryn's physical pressure

---

### Vorath — The Architect *(Final Boss, The Blighted Maw)*

Three phases. The ultimate test of everything the player has learned.

**Phase 1 — The Architect Revealed**
Vorath in his true form — a pure entity from a previous cycle, now utterly corrupted. Uses distorted versions of all four party class abilities.

| Skill | Mirrors |
|---|---|
| **Dark Smite** | Corrupted Vael — hits all party with dark holy damage |
| **Void Strike** | Corrupted Ryn — multi-hit physical |
| **Chaos Bolt** | Corrupted Lyra — random element each cast |
| **Death Touch** | Corrupted Silas — applies poison, bleed, and stun simultaneously |

**Phase 2 — The Unraveling Manifest**
Vorath channels The Unraveling directly. All attacks become AoE. He gains rotating elemental immunities — players must track which element he absorbs each round. Lyra's summons are dispelled. Vael's Resurrection becomes critical.

**Frank's Revelation — Between Phase 2 and Phase 3**
As Vorath begins his final transformation, Frank steps forward and abandons the merchant's mask. His true identity is revealed: an ancient entity from a previous cycle who, unlike Vorath, chose to fight for balance rather than ruin. His real name — never spoken once across the entire game — is said aloud here for the first time. He uses his true power to debuff Vorath before Phase 3 begins, then joins as a 5th party member. *(As built: he fights on his own after each Vorath turn rather than taking menu commands; true name placeholder "Faranoth".)*

Frank's combat skills (Phase 3 only):

| Skill | Effect |
|---|---|
| **[True Name]'s Blessing** | Restores HP to all party members — a callback to every "on the house" moment across the whole game |
| **Balance's Judgment** | Massive attack exploiting Vorath's now-exposed weakness |
| **The Final Invoice** | Frank's ultimate — deals damage scaled to everything Vorath has destroyed. Always connects. |

**Phase 3 — The Void Form**
Vorath transforms into pure void energy. DEF and RES drop — finally vulnerable — but damage spikes dramatically. Each round he charges **The Final Unraveling**, a party-wipe attack if allowed to complete. Frank's debuff from the revelation buys one free round before the charge begins. A race against time — Rising Dragon, Shadowstep, Divine Wrath, Thunderstrike, and Frank's Balance's Judgment are the win conditions.

---

## Act II — Kingdom Dungeons

### Kingdom 1 — Nordveil *(Tundra)*

**Context:** The Frozen Sovereign has locked Nordveil in a permanent blizzard, slowly freezing the population into submission. The party ascends the mountain range north of the Heartlands and breaches the Sovereign's citadel.

**Town — Nordveil**
- Before cleansing: Perpetual blizzard, people huddled indoors, roads impassable, shops closed
- After cleansing: Blizzard clears, warm fires lit in every window, expanded shops and new NPCs return

**Dungeon — The Frozen Citadel**
A massive ice fortress built into the mountainside. Frozen corridors, vaulted glacial chambers, and treacherous paths toward the Sovereign's throne.

*Unique mechanic — Frozen Chests:* Valuable loot is encased in ice blocks. Lyra using any Fire stance spell near one thaws it open — rewards keeping Lyra in the right stance outside of combat.

*Structure:*
1. Mountain Approach — Exterior cliffs, wind-battered enemies, frozen villagers as lore objects
2. Outer Citadel — Ice fortress corridors, slippery tile sections
3. Inner Sanctum — More elite enemies, Act II armor set pieces in frozen chests
4. The Throne Room — The Frozen Sovereign boss fight

**Mini-boss — The Frost Warden** *(visible on-screen, mid-dungeon)*
An elite corrupted knight guarding the inner sanctum gate. Can freeze one party member solid for an entire round. First single-enemy encounter outside a boss fight — teaches boss-style resource management before the Sovereign.

---

### Kingdom 2 — Duskara *(Desert)*

**Context:** The Burning Tyrant has seized an ancient buried power site beneath the desert and is amplifying The Unraveling through it, turning Duskara into an uninhabitable inferno. The party descends into the buried temple to cut off the source.

**Town — Duskara**
- Before cleansing: Scorched streets, perpetual heatwave, sand dunes burying outer buildings, water scarce
- After cleansing: Heat breaks, a hidden oasis blooms at the town's edge, merchants and traders return

**Dungeon — The Sunken Sanctum**
An ancient temple half-swallowed by sand, its lower chambers blazing with corrupted fire energy. Crumbling sandstone halls descend through increasing heat toward the Tyrant's fire chamber.

*Unique mechanic — Fire Hazard Tiles:* Certain floor sections are actively burning and deal damage when walked through. Multiple paths exist through each room — some safe, some fast but costly. Rewards exploration and route planning.

*Structure:*
1. Desert Surface — Ruins and buried temple entrance, introduction to fire tiles
2. Upper Sanctum — Partially buried halls, ancient lever/switch mechanisms open sealed chambers
3. Deep Sanctum — Fully underground, heaviest enemy density, Act II armor set pieces in sealed chambers
4. The Fire Chamber — The Burning Tyrant boss fight

**Mini-boss — The Blazing Sentinel** *(visible on-screen, mid-dungeon)*
A corrupted fire elemental fused with a warrior host. Can apply burn to multiple party members simultaneously — the first widespread AoE status threat. Teaches the value of Vael's Purify and Radiance used back-to-back.

---

### Kingdom 3 — Selavon *(Coastal)*

**Context:** The Drowned Admiral controls the seas around Selavon, has sunk the kingdom's fleet, and is flooding the coastline to cut off trade and starve the population. The party fights through the half-submerged fortress to end the siege.

**Town — Selavon**
- Before cleansing: Storm-ravaged, perpetual lightning storms, harbor flooded, fishing boats destroyed
- After cleansing: Skies clear, harbor drains, fishing and sea trade resume — the most reward-rich post-cleanse town in the game

**Dungeon — The Drowned Fortress**
A naval fortress half-sunk into the sea. Upper levels are accessible but lower chambers are fully flooded. The final confrontation takes place on the exposed deck of the Admiral's sunken flagship.

*Unique mechanic — Flooded Corridors:* Submerged paths slow party movement and grant enemies an AGI bonus in water — narrowing Silas's turn-order advantage. Players choose between faster dry paths (guarded by tougher enemies) or slower flooded paths.

*Structure:*
1. Destroyed Harbor — Beached ships and collapsed docks, introduction to flooded sections
2. Fortress Exterior — Partially submerged outer walls, lightning rod hazards that periodically strike an area
3. Flooded Interior — Water-filled chambers, Act II armor set pieces in above-water alcoves
4. The Admiral's Deck — The Drowned Admiral boss fight on the tilted deck of the sunken flagship

**Mini-boss — The Admiral's First Mate** *(visible on-screen, mid-dungeon)*
A corrupted naval commander with unusually high AGI — may act before Silas. Calls in a party-wide lightning strike once per phase. The most challenging Act II mini-boss and a direct preview of the Admiral's paralysis mechanics.

---

## Town & NPC Dialogue System

### Town Roster

| Town | Act | Region | Purpose |
|---|---|---|---|
| **Verdance** | I | Forest Heartlands | Starting village, tutorial hub, player's origin |
| **Edenmere** | I | Forest Heartlands | Mid-Act I waypoint between dungeons |
| **Nordveil** | II | Tundra Kingdom | Kingdom capital, gateway to The Frozen Citadel |
| **Duskara** | II | Desert Kingdom | Kingdom capital, gateway to The Sunken Sanctum |
| **Selavon** | II | Coastal Kingdom | Kingdom capital, gateway to The Drowned Fortress |
| **The Threshold** | III | Blighted Maw border | Last safe haven before the final descent — inn is free, shrine has unlimited uses |

---

### Town Structure

Every town has the same core layout:

| Building | Function |
|---|---|
| **Inn** | Rest to restore full HP and MP for a gold cost. Also the save point. |
| **Item Shop** | Consumables — potions, antidotes, elixirs, remedies |
| **Equipment Shop** | Weapons and armor — UI filters to show only items each character can equip |
| **Shrine** | Free HP/MP restore once per dungeon visit |
| **Town Square** | Open area where lore NPCs gather |

Frank appears as a roaming NPC somewhere in each town after being recruited, independent of the town shops.

---

### NPC Types

| Type | Visual Indicator | Function |
|---|---|---|
| **Story NPC** | Exclamation mark above head | Plot-critical — must speak to these to advance the narrative |
| **Lore NPC** | No indicator | World-building flavor — 1–2 lines, dialogue changes after cleansing |
| **Shop NPC** | Storefront context | Runs item and equipment shops |
| **Innkeeper** | Inn context | Manages rest and save |
| **Shrine Keeper** | Shrine context | Offers limited free restoration |
| **Frank** | Unique sprite | Merchant services, level-scaled accessories after level 11 |

---

### Dialogue System

**Presentation**
- Text box fixed at the bottom of the screen — classic FF style
- Character portrait in the bottom-left corner when a named character speaks (party members, Frank, story NPCs, bosses)
- No portrait for generic lore NPCs
- No voice acting — pixel font, text only

**Controls**
- **A button:** Advance dialogue / confirm menu selection
- **B button:** Close dialogue / cancel out of shop
- **D-pad:** Navigate shop menus and dialogue choice options

**Branching Dialogue**
Used only for story NPCs and key decisions. Simple two-option prompt — "Not yet" always returns the player to the world without consequence.

**Lore NPC Rules**
- Maximum two lines of dialogue per NPC per visit
- Always hints at something useful — enemy type ahead, lore, item location
- Never repeats the same line twice in the same town visit
- Entirely new dialogue after cleansing

---

### Town State Changes

**Before Cleansing (Act II towns)**

| Element | State |
|---|---|
| Visual | Wasteland corruption, grey palette, warped architecture |
| Music | Tense, sparse, corrupted theme |
| Inn | Open but expensive |
| Item Shop | Open — basic potions and antidotes only |
| Equipment Shop | Closed |
| Shrine | Defiled — non-functional |
| Lore NPCs | Fearful, hidden indoors — dialogue reflects oppression |
| Story NPCs | Available — give dungeon mission and context |

**After Cleansing (Act II towns)**

| Element | State |
|---|---|
| Visual | Natural biome restored, full color palette, repaired buildings |
| Music | Warm, hopeful restored theme |
| Inn | Open, cheaper — innkeeper grateful |
| Item Shop | Full stock + high-tier consumables unlocked |
| Equipment Shop | Open — Act II weapons, armor, and set pieces available |
| Shrine | Restored — one free use per return visit |
| Lore NPCs | Out in town square, new dialogue reflecting relief and rebuilding |
| Frank | Refreshes accessory stock on revisit |

**Verdance — Unique Progression**
Verdance is never corrupted but evolves across the game:
- Act I start: Small, quiet, fearful — people sense something is wrong
- After Act I: More hopeful — party's reputation grows, new NPCs arrive
- After Act II: Hub town — representatives from liberated kingdoms appear
- Act III: Fully thriving — the contrast with The Blighted Maw ahead is intentional

---

## Controller Mapping

### Exploration (Overworld & Dungeons)

| Input | Action |
|---|---|
| **D-pad / Left Stick** | Move character |
| **A** | Interact / Talk / Confirm |
| **B** | Hold to run (Milestone 32) / Cancel |
| **X** | Open inventory (not built: Items is in the pause menu) |
| **Y** | Open world map |
| **Start** | Pause menu (the only way to open it since 32) |
| **Select** | Formation menu (swap rows outside battle; built in 32a) |

### Battle

| Input | Action |
|---|---|
| **D-pad** | Navigate action menus / select target |
| **A** | Confirm action |
| **B** | Back / cancel current selection |
| **X** | Shortcut to Item menu |
| **Y** | Shortcut to Defend action |
| **L1 / R1** | Cycle between party members when selecting actions |
| **Start** | Pause / options |

A always confirms, B always cancels — consistent across exploration and battle.

**Keyboard (for PC development), built in Milestone 17c:** arrows or WASD = D-pad, Z / Enter / Space = A, X / Esc / Backspace = B, C = X button, V = Y button, Q / E = L1 / R1, Tab = Start, F = Select. **As built in exploration (Milestone 32):** Start / Tab opens the pause menu; holding B (X / Esc) runs; Select / F opens Formation; Y or M opens the map; X (inventory) isn't bound - Items lives in the pause menu. **In battle:** Auto is a command (B stops it); battle speed 1x-3x is in Settings.

---

## Save System

| Type | Trigger | Behavior |
|---|---|---|
| **Manual Save** | At any Inn or Shrine | Saves to one of 3 save slots — classic FF-style |
| **Auto-Save** | After every major event | Silent background save after boss defeats, party rescues, and region clears — a safety net |
| **Suspend Save** | Closing the app / Home button | Saves exact game state instantly including mid-dungeon position. Resumes from the exact same spot. Deleted on load — single use. |

No saving during battle. Suspend save is the only way to exit mid-fight — it resumes the battle in progress. *(As built: the fight restarts from its beginning.)*

### Save File Display

Each of the 3 save slots shows:

```
┌──────────────────────────────────────┐
│ [Vael Lv.12] [Ryn Lv.12]            │
│ [Lyra Lv.12] [Silas Lv.12]          │
│                                      │
│ Location: The Monastery              │
│ Play Time: 04:32    Gold: 1,840      │
└──────────────────────────────────────┘
```
