# Cory's Playthrough

This is the one list of things to try in the full playthrough on the Retroid Pocket 6. Check items off as you go and add a word or two of notes. Claude updates this file after each round of fixes, and new items are marked **NEW**. The same list is in the Test Tracker (http://webpi.local:8089/#/p/divine-light), where you can check items off and log bugs from your phone.

Act I was played by hand before the combat rework. **Most of Act II and all of Act III have never been played by a human:** they were built and tuned with the combat simulator while you were away. Those sections matter most.

The game writes a balance log for every session. Claude pulls it off the Retroid over USB, so there's no need to write down numbers from fights. Just note how fights *felt*.

## Before you start

- [ ] **Get the new build.** Plug in the Retroid and ask Claude to install it, or run `adb install -r build/divine_light.apk` from the project folder.
- [ ] **New game or Continue:** your saves live on the device. A new game tests the whole story; Continue picks up where you left off.
- **Auto-win, if a fight drags:** hold **L1 + R1** and press **Select** (F3 on a keyboard). Note it here whenever you use it. Needing to skip is feedback too.
- **Buttons follow the printed labels:** A confirms, B cancels, X opens items in battle, Y defends (and opens the map outside battle), Start pauses.

## 1. The four fixes from your first playthrough (NEW)

- [ ] **Selling (NEW):** in any shop, press left or right to switch between Buy and Sell. Items sell for half the lowest price any shop asks for them. Gear that no shop sells, like set pieces, gets a value from its stats. Are the prices fair?
- [ ] **Items and Magic outside battle (NEW):** the pause menu now starts with **Items** and **Magic**. Use a Potion, an Ether, an Elixir, or a Phoenix Feather on someone, and cast Holy Light, or Ryn's Vital Touch if he has Qi. The game refuses rather than wastes a potion on someone at full HP. Clear?
- [ ] **A failed Run costs the round (NEW):** when Run fails, nobody in the party acts and every enemy gets a turn. Fair, or too harsh?
- [ ] **Act II side quests open on arrival (NEW):** in Nordveil, Duskara, and Selavon, the two optional quests are offered the first time you reach the town, before the boss. Their givers (the woodcutter, the weaver, the sailor) are out in the bad weather now too. The hunts were tuned for after the boss, so expect them to be tougher if you do them first. Too tough?

- [ ] **Half as many dungeon fights (NEW):** your logs showed a fight every 5 to 6 seconds in dungeons, and you ran from 81 of 113 in Act II. Now they come about half as often and give 1.5x XP and gold. Better? Still too many, or too few?
- [ ] **Tougher bosses (NEW):** the Act II and III bosses and stair guards have 40% more HP and 10% more attack (Vorath 20% more HP). Every boss so far fell in 3 to 8 rounds with the party above 75% HP. The First Mate and the Drowned Admiral are your first test. Note how many rounds they take and how close it gets.

## 1b. Fixes from the 2026-12-14 code review (NEW)

- [ ] **Saving at an inn (bug #4, NEW):** stay at an inn and save, pressing A a few extra times on the way. You should pay once, see one save screen, and be able to walk afterwards. (Extra A presses during the inn's black screen used to start more stays and stack save screens, which left the game paused.)
- [ ] **Fewer dungeon fights, for real this time (NEW):** last week's change only partly reached Act II and the Maw; they were still using Act I's spacing. Fights there should now feel noticeably further apart.
- [ ] **Back where you were (NEW):** after a fight that starts on ice, a burning floor, or in flood water, you're put back on that spot, not at the floor's entrance.
- [ ] **Statuses end with the battle (NEW):** a hero poisoned or stunned as the last enemy falls no longer starts the next fight that way.

## 1c. Comfort and speed (Milestone 32, NEW)

- [ ] **Run (NEW):** hold B on the map to run at double speed. The pause menu is on **Start** only now. Does running feel right? Do you miss B for the menu?
- [ ] **Formation (NEW):** Select on the map, or Formation in the pause menu. A (or left / right) moves a hero between the front and back row, free. The line at the bottom says what the row changes for that hero.
- [ ] **Settings (NEW):** in the pause menu and on the title screen: music volume, sound volume, text speed (Slow / Normal / Fast / Instant), battle speed (1x / 2x / 3x). They stay set between sessions. Which speeds do you end up using?
- [ ] **Auto (NEW):** a battle command under Defend. Everyone repeats their last action every round (items and Swap Row become Attack, and a skill you can't pay for becomes Attack). B stops it; the round finishes, then the menu comes back. Useful for ordinary fights?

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

- [ ] **The new defeat movie** (the four strike, Frank's celestial form, Vorath shatters). It plays its stand-in music for now; its own track is still to be made.
- [ ] **The farewell scene** with Frank.
- [ ] **The epilogue:** this is still the old, slow ~60 s one, due to be cut to ~30 s. Note anything you'd want in or out.
- [ ] **After the credits:** the post-game save continues in the cleansed world, and Frank's stall is an echo. Does that feel like a good ending state?

## 7. Bugs and odd moments

- [ ] **Anything else:** log it in the Test Tracker's bug list (or note it here) with where you were and what you pressed.
