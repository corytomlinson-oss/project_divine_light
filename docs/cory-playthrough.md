# Cory's Playthrough

This is the one list of things to try in the full playthrough on the Retroid Pocket 6. Check items off as you go and add a word or two of notes. Claude updates this file after each round of fixes, and new items are marked **NEW**. The same list is in the Test Tracker (http://webpi.local:8089/#/p/divine-light), where you can check items off and log bugs from your phone.

Act I was played by hand before the combat rework. **Most of Act II and all of Act III have never been played by a human:** they were built and tuned with the combat simulator while you were away. Those sections matter most.

The game writes a balance log for every session. Claude pulls it off the Retroid over USB, so there's no need to write down numbers from fights. Just note how fights *felt*.

## Before you start

- [ ] **Get the new build.** Plug in the Retroid and ask Claude to install it, or run `adb install -r build/divine_light.apk` from the project folder.
- [ ] **New game or Continue:** your saves live on the device. A new game tests the whole story; Continue picks up where you left off.
- **Auto-win, if a fight drags:** hold **L1 + R1** and press **Select** (F3 on a keyboard). Note it here whenever you use it. Needing to skip is feedback too.
- **Buttons follow the printed labels:** A confirms, B cancels, X opens items in battle, Y defends (and opens the map outside battle). On the map, Start opens the pause menu, holding B runs, and Select opens Formation.

## 1. Fixes from your first playthrough

- [ ] **Selling:** in any shop, press left or right to switch between Buy and Sell. Items sell for half the lowest price any shop asks for them. Gear that no shop sells, like set pieces, gets a value from its stats. Are the prices fair?
- [ ] **Items and Magic outside battle:** the pause menu now starts with **Items** and **Magic**. Use a Potion, an Ether, an Elixir, or a Phoenix Feather on someone, and cast Holy Light, or Ryn's Vital Touch if he has Qi. The game refuses rather than wastes a potion on someone at full HP. Clear?
- [ ] **A failed Run costs the round:** when Run fails, nobody in the party acts and every enemy gets a turn. Fair, or too harsh?
- [ ] **Act II side quests open on arrival:** in Nordveil, Duskara, and Selavon, the two optional quests are offered the first time you reach the town, before the boss. Their givers (the woodcutter, the weaver, the sailor) are out in the bad weather now too. The hunts were tuned for after the boss, so expect them to be tougher if you do them first. Too tough?

- [ ] **Half as many dungeon fights:** your logs showed a fight every 5 to 6 seconds in dungeons, and you ran from 81 of 113 in Act II. Now they come about half as often and give 1.5x XP and gold. (The 2026-12-14 build fixed this for Act II and the Maw, which were still using Act I's spacing.) Better? Still too many, or too few?
- [ ] **Tougher bosses:** the Act II and III bosses and stair guards have 40% more HP and 10% more attack (Vorath 20% more HP). Every boss so far fell in 3 to 8 rounds with the party above 75% HP. The First Mate and the Drowned Admiral are your first test. Note how many rounds they take and how close it gets.

## 1b. Fixes from the 2026-12-14 code review (NEW)

- [ ] **Saving at an inn (bug #4, NEW):** stay at an inn and save, pressing A a few extra times on the way. You should pay once, see one save screen, and be able to walk afterwards. (Extra A presses during the inn's black screen used to start more stays and stack save screens, which left the game paused.)
- [ ] **Back where you were (NEW):** after a fight that starts on ice, a burning floor, or in flood water, you're put back on that spot, not at the floor's entrance.
- [ ] **Statuses end with the battle (NEW):** a hero poisoned or stunned as the last enemy falls no longer starts the next fight that way.

## 1c. Comfort and speed (Milestone 32, NEW)

- [ ] **Run (NEW):** hold B on the map to run at double speed. The pause menu is on **Start** only now. Does running feel right? Do you miss B for the menu?
- [ ] **Formation (NEW):** Select on the map, or Formation in the pause menu. A (or left / right) moves a hero between the front and back row, free. The line at the bottom says what the row changes for that hero.
- [ ] **Settings (NEW):** in the pause menu and on the title screen: music volume, sound volume, text speed (Slow / Normal / Fast / Instant), battle speed (1x / 2x / 3x). They stay set between sessions. Which speeds do you end up using?
- [ ] **Auto (NEW):** a battle command under Defend. Everyone repeats their last action every round (items and Swap Row become Attack, and a skill you can't pay for becomes Attack). B stops it; the round finishes, then the menu comes back. Useful for ordinary fights?

## 1d. New enemy art, batch 1 (Milestone 33, NEW)

The 11 regular Act II enemies are hand-drawn now instead of recolored Act I monsters. Each picture shows both animation frames, large, and then the enemy in a real battle. Check off the ones you like; for any you'd change, tap it, mark it **Issue**, and say what's off. You'll also meet them in Nordveil, Duskara and Selavon on the Retroid.

- [ ] **Frost Wraith (NEW):** a hooded frost shroud with cold eyes and an icy claw (Northern Tundra, Frozen Citadel).
  - ![Frost Wraith](../previews/m33/frost_wraith.png)
- [ ] **Corrupted Knight (NEW):** black iron armor, a horned helm with a violet visor, sword and tower shield (Tundra, Citadel).
  - ![Corrupted Knight](../previews/m33/corrupted_knight.png)
- [ ] **Tundra Troll (NEW):** a hunched brute in a fur mantle with tusks and an ice-crusted club (Tundra).
  - ![Tundra Troll](../previews/m33/tundra_troll.png)
- [ ] **Blizzard Hawk (NEW):** a white hawk mid-swoop (Tundra).
  - ![Blizzard Hawk](../previews/m33/blizzard_hawk.png)
- [ ] **Dust Golem (NEW):** sandstone blocks around a burning rune, sand trickling out (Duskara Wastes, Sunken Sanctum).
  - ![Dust Golem](../previews/m33/dust_golem.png)
- [ ] **Scorched Mage (NEW):** a smouldering robe with fire in its palm (Wastes, Sanctum).
  - ![Scorched Mage](../previews/m33/scorched_mage.png)
- [ ] **Dune Marauder (NEW):** a veiled raider with a scimitar and a loot sack (Wastes).
  - ![Dune Marauder](../previews/m33/dune_marauder.png)
- [ ] **Sea Specter (NEW):** a drowned sailor's ghost with kelp and a sea-green lantern (Selavon Coast, Drowned Fortress).
  - ![Sea Specter](../previews/m33/sea_specter.png)
- [ ] **Coral Brute (NEW):** a coral-grown hulk with a giant pincer (Coast, Fortress).
  - ![Coral Brute](../previews/m33/coral_brute.png)
- [ ] **Tidal Witch (NEW):** kelp hair, a shell crown and a driftwood staff with a sea orb (Coast, Fortress).
  - ![Tidal Witch](../previews/m33/tidal_witch.png)
- [ ] **Storm Gull (NEW):** a gull with lightning crackling along its wings (Coast).
  - ![Storm Gull](../previews/m33/storm_gull.png)

## 1e. New enemy art, batch 2 (Milestone 33, NEW)

The Act II mini-bosses (now bigger, like the Act I wardens), the Ice Knight and the four Act II side-quest monsters (also bigger, since you fight them alone). Same as batch 1: check off the ones you like, mark any you'd change as **Issue** with a note.

- [ ] **Frost Warden (NEW):** the Frozen Citadel's guard: pale frost plate, ice crystals growing from the shoulders, a crest of icicles and an ice-crusted halberd.
  - ![Frost Warden](../previews/m33/frost_warden.png)
- [ ] **Ice Knight (NEW):** the knights the Frozen Sovereign summons, two at a time: armor of living ice and an ice blade held upright (shown with the Sovereign).
  - ![Ice Knight](../previews/m33/ice_knight.png)
- [ ] **Blazing Sentinel (NEW):** the Sunken Sanctum's guard: bronze temple armor fused with a fire spirit, a column of flame for legs, a fireball in one hand and a burning khopesh in the other.
  - ![Blazing Sentinel](../previews/m33/blazing_sentinel.png)
- [ ] **First Mate (NEW):** the Drowned Fortress's guard: a drowned duellist lunging with a rapier, a red bandana, a sea-coat with gold epaulettes and lightning in his off hand.
  - ![First Mate](../previews/m33/first_mate.png)
- [ ] **Marauder Chief (NEW):** the Duskara side quest: a big bearded raider with a gold-banded headwrap, a heavy scimitar and the stolen Sun Disc on his belt.
  - ![Marauder Chief](../previews/m33/marauder_chief.png)
- [ ] **Snowmane (NEW):** the Nordveil side quest: a white wolf the size of a horse, a frosted mane, cold blue eyes, snarling.
  - ![Snowmane](../previews/m33/snowmane.png)
- [ ] **Dune Stalker (NEW):** the Duskara side quest: a colossus of fused sandstone, knuckle-walking, a gold sun crest on its brow and burning slit eyes.
  - ![Dune Stalker](../previews/m33/dune_stalker.png)
- [ ] **Reef Horror (NEW):** the Selavon side quest: a coral-grown mound with one great eye, a jagged mouth and tentacles, one raised to strike.
  - ![Reef Horror](../previews/m33/reef_horror.png)

## 1f. New enemy art, batch 3 (Milestone 33, NEW)

The Act III enemies of the Blighted Reach and the Maw, the Hollow Custodian (the portal key's frame) and the two Act III side-quest monsters. Same as before: check off the ones you like, mark any you'd change as **Issue** with a note.

- [ ] **Unraveled Soul (NEW):** what the Maw makes of a hero: a hollow hooded figure coming apart into loose threads below the waist, a broken half-halo and a blackened holy sword.
  - ![Unraveled Soul](../previews/m33/unraveled_soul.png)
- [ ] **Entropy Shade (NEW):** a teardrop of shadow with a void hole in the middle that drinks your MP; blue motes of stolen mana drift around it.
  - ![Entropy Shade](../previews/m33/entropy_shade.png)
- [ ] **Null Sentinel (NEW):** a construct of floating void stone with hovering fists and a prism eye that changes color as it picks which elements to shrug off.
  - ![Null Sentinel](../previews/m33/null_sentinel.png)
- [ ] **Architect's Thrall (NEW):** the elite: a towering knight in violet-black plate etched with glowing lines, a compass-ring halo and a great iron maul.
  - ![Architect's Thrall](../previews/m33/architects_thrall.png)
- [ ] **Hollow Custodian (NEW):** the portal key fight: an empty suit of grey ceremonial armor leaking dust, two violet lights in its hood, the key's black ring on its back and a lantern-staff burning void-violet.
  - ![Hollow Custodian](../previews/m33/hollow_custodian.png)
- [ ] **Oathbreaker (NEW):** Vael's side quest: a fallen Nordveil knight in cracked grey plate, a torn blue tabard, a broken oath-chain on his wrist and a snapped sword still raised.
  - ![Oathbreaker](../previews/m33/oathbreaker.png)
- [ ] **Grave Robber (NEW):** Silas's side quest: a hunched ghoul in a tattered cloak, a shovel over his shoulder, a lantern held out and a string of stolen lockets.
  - ![Grave Robber](../previews/m33/grave_robber.png)

## 1g. Frank's true form, the fall's music, a shorter epilogue (Milestone 33, NEW)

The rest of Milestone 33. These three are things to look at (and listen to) when you reach the end; the picture shows the first.

- [ ] **Frank's true form in battle (NEW):** when Frank reveals himself in Vorath's third phase he now stands beside the party as Faranoth (halo, wings of light, his beard and the green and red of his old clothes, merchant's scales), matching his look in the defeat movie. F10 on any map doesn't show this one; it's in the fight itself.
  - ![Faranoth](../previews/m33/faranoth.png)
- [ ] **The defeat movie's own music (NEW):** a new fast track instead of Vorath's battle theme: a beat for each hero's shot, dark under the Unraveling, lifting as Frank throws it back, climbing through the final strike and cutting off at the freeze frame. F10 on any map previews the movie.
- [ ] **The shorter epilogue (NEW):** ~32 s instead of ~60: the three kingdoms at dawn (the skylines drift now), the four walking home to Verdance while Frank walks into the light, then the title, credits and The End. The void shot was cut, since the defeat movie already ends on it.
  - ![Epilogue frames](../previews/m33/epilogue.png)

## 1h. New enemy art: the Act I side-quest monsters (Milestone 33, NEW)

The last three recolors, redrawn at your request. A little bigger than regular enemies since you fight them alone, but small enough to stand on the forest map (the bottom of each picture shows them there).

- [ ] **Grey Fang (NEW):** the wolf in the farmer's field: gaunt and ash-grey, hackles up, jaws open, a torn ear.
  - ![Grey Fang](../previews/m33/grey_fang.png)
- [ ] **Wreck Ghoul (NEW):** at the smith's wrecked cart: a dead farmer in moss-rotted overalls and a torn straw hat, pitchfork raised, dripping rot.
  - ![Wreck Ghoul](../previews/m33/wreck_ghoul.png)
- [ ] **Cutpurse (NEW):** on the ravine road: a hooded thief with a red scarf over his face, a knife held low and the shopkeeper's strongbox under his arm.
  - ![Cutpurse](../previews/m33/cutpurse.png)

## 1i. The bestiary (Milestone 34, NEW)

- [ ] **Bestiary (NEW):** a new page in the pause menu (Start, then Bestiary). Every enemy in the order you meet them, "???" until you've fought it. Each entry shows the monster's battle sprite, its HP, how many you've defeated, where it lives, what it's weak or immune to and what it does. Up / Down move through the list, L1 / R1 jump a page, Left / Right scroll a long entry. Your existing save fills in what it proves you've fought (bosses and side-quest monsters you've beaten, and the enemies of every area you've explored), so it won't start empty. Anything wrong or missing in an entry?
  - ![Bestiary](../previews/m34/bestiary.png)

## 1j. Fewer random fights (from your Act II logs, NEW)

- [ ] **Running doesn't bring fights faster (NEW):** holding B to run now counts each step as half toward the next random fight, so fights come about as often per minute whether you walk or run.
- [ ] **More room between dungeon fights (NEW):** Act II dungeons now give 40-60 steps between random fights (was 28-44), the Blighted Maw 36-54 (was 24-40). Does the Maw feel right, too busy or too empty?
- [ ] **Areas you've outleveled go quiet (NEW):** once your party's average level is 3 or more above what an area is built for, its random fights come half as often (Act I areas from level 10, Nordveil 12, Duskara 14, Selavon 16, the Reach 19, the Maw 24). Going back through old areas should feel calm.

## 1k. A harder Vorath (from your Act III log, NEW)

Your saves in slots 1 and 2 are at the Threshold (level 17), before the Maw, so you can replay the last dungeon and fight him again.

- [ ] **Vorath can't be stunned (NEW):** stuns used to cost him 3 of his 9 turns. Now the battle log says "Vorath can't be stunned!" and he keeps acting.
- [ ] **Vorath hits harder and lasts longer (NEW):** 20% more damage from his attacks and spells, 15% more HP. In your fight nobody went down and the Final Unraveling only reached 1 of 4. Note the rounds, KOs, and how far the countdown gets.
- [ ] **Bosses resist stuns longer (NEW):** after a stun, every boss and stair guard now shrugs off stuns for 3 of its own turns (was 2), so it loses at most one turn in four. Do Act II and III bosses still feel about right?

## 1l. Exit on the title screen (NEW)

- [ ] **Exit (NEW):** the last option on the title screen closes the game. A suspended game is kept, so Resume is still there next time.

## 1m. Send logs (NEW)

- [ ] **At home:** Settings (title screen or pause menu) -> Send logs. It says how many it sent.
- [ ] **Away from home, or with Wi-Fi off:** it says it can't reach the store within a few seconds, and the logs go the next time you send from home.

## 2. On the Retroid Pocket 6

- [ ] **Buttons:** every menu, battle, and cutscene uses A to confirm and B to go back. Anything that feels backwards?
- [ ] **Text size:** battle messages, the shop, the quest log, the Status screen, the map. Readable at arm's length?
- [ ] **The suspend save:** press Home mid-dungeon, switch to another app, come back. Then close the game from the recent-apps list mid-fight and relaunch: the title screen should offer **Resume**.
- [ ] **Stutter:** note any, especially at battle starts (the mosaic), boss phase changes, and the movies.
- [ ] **Battery:** note the battery at the start and end of a session.
- [ ] **The launcher icon** (the sword in the light). OK?

## 3. Act I

- [ ] **Your starting dungeon and its escape warden.** Remember the Hollow Warden's trick: when it raises its hammer, **Defend (Y)** that turn. Does the telegraph read now that you know?
- [ ] **Side quests before each dungeon:** each next dungeon stays sealed until its two town quests are done. Does the "!" and "?" over people's heads guide you?
- [ ] **The last Act I dungeon with three heroes:** this is the open balance question from the combat rework. If the boss falls with the party above about 75% HP, it's too easy. The balance log will show it; just say how it felt.
- [ ] **The Act I finale movie** (the bosses falling, then the Act II teaser). Still good?

## 4. Act II: never played by hand

The expected levels are Nordveil 7 to 9, Duskara 9 to 11, and Selavon 11 to 13. Note your level when you arrive in each town.

### Nordveil and the Frozen Citadel

- [ ] **The north pass opens** after Act I, and the Northern Tundra is grey and violet until Nordveil is freed.
- [ ] **The Frozen Gate quest:** the captain sends you for the scout's pack, and it gives you the key.
- [ ] **Sliding ice:** in the Citadel's first floors you slide until you hit something. Fun, or fiddly on the D-pad?
- [ ] **Frozen chests:** they need Lyra in Fire stance (she keeps her stance after a battle). Did you figure that out?
- [ ] **The Frost Warden and the Frozen Sovereign** (three phases: Ice Knights, then he absorbs them). Readable? Too long?
- [ ] **The victory scene and card:** the town comes alive, the land colors back in.

### Duskara and the Sunken Sanctum

- [ ] **Burning floors** cost HP but never knock anyone out. Is the damage noticeable without being annoying?
- [ ] **Levers:** side rooms are sealed until the floor's lever is pulled. Clear?
- [ ] **Dust Golems** are immune to earth. Did you notice the message?
- [ ] **The Burning Tyrant:** in phase 3 he switches between ice and lightning every cast.

### Selavon and the Drowned Fortress

- [ ] **Wading:** you're slower in water, and a fight that starts in water gives the enemies extra speed. Did it feel fair?
- [ ] **Lightning rods:** they crackle, then strike if you're within 2 tiles. Readable rhythm?
- [ ] **The Drowned Admiral's Maelstrom Bolt:** telegraphed, then hits everyone. Defend halves it and Sanctuary stops it. Did you find the answer?
- [ ] **The harbormaster's gift** after freeing Selavon (2000 gold and 3 Elixirs).

### Across Act II

- [ ] **Armor sets:** a full set changes the hero's look and masters its bonus for good. Did you complete one? Does the new look show on the map, in battle, and in the pause menu?
- [ ] **The kingdom blessings** from the second optional quest in each town (+3 RES, DEF, or AGI for everyone). Worth it?
- [ ] **Difficulty in general:** too easy, about right, too hard?

## 5. Act III: never played by hand

The expected levels are 14 to 21.

- [ ] **The Blighted Reach and the Threshold** (free inn, unlimited shrine, Frank's stall).
- [ ] **The portal key:** three quests in order (the Frame, the Core, the Binding). Does Frank's hint at who he is land?
- [ ] **The Blighted Maw's echo floors** (ice, then fire, then water). Too much repetition from Act II?
- [ ] **The five optional quests** (one per hero plus the Verdance archivist). The best accessories in the game.
- [ ] **Vorath, phase 1 and 2:** in phase 2 he is immune to one element each turn, rotating, and the battle log names it.
- [ ] **Vorath, phase 3 and Frank's revelation:** Frank joins, acts after every Vorath turn, and the Final Unraveling counts down 4 turns. Tense, or unfair?
- [ ] **Vorath's difficulty:** how many rounds did the whole fight take, what level was the party, and how close did it get (anyone KO'd, HP at the end)? Too easy, about right, too hard? The balance log records it too.

## 6. The ending

- [ ] **The new defeat movie** (the four strike, Frank's celestial form, Vorath shatters), on its own track now.
- [ ] **The farewell scene** with Frank.
- [ ] **The epilogue:** cut to ~32 s (see 1g). Note anything you'd want in or out.
- [ ] **After the credits:** the post-game save continues in the cleansed world, and Frank's stall is an echo. Does that feel like a good ending state?

## 7. Bugs and odd moments

- [ ] **Anything else:** log it in the Test Tracker's bug list (or note it here) with where you were and what you pressed.
