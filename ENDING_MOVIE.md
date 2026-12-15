# The new ending: the fall of Vorath (done, Milestone 33)

Cory, 2026-11-10: the Act III ending movie is slow and not thematic. He wants an action scene
showing Vorath's defeat, in a "16-bit" look with real animation, built in pieces across sessions.

## Decided

- **Order:** battle won -> **the defeat movie** (new, ~40s, fast new track) -> the farewell scene
  (`ending.scene`, unchanged) -> **the epilogue** (the old `EndingMovie`, cut from ~60s to ~30s,
  movement in every shot, then title and credits).
- **16-bit look:** the game stays 320x180. Movie actors are drawn natively at about 60px tall in
  128x112 frames (the walk sprites are 16x32 doubled), posed from joint angles and shaded along
  colour ramps: `divine-light/assets/movie/source/hires.py`. One builder per actor
  (`build_<name>_hd.py`), one row of frames per sheet, feet on y=100, facing left.
- **Hero looks:** one design per hero, their Act III form; the divine light transfigures them into
  it for the final blow, whatever they're wearing. (Cory agreed 2026-11-10: one design per hero,
  based on the most advanced set.)
- **Frank:** gets a celestial true form for the moment he holds back the Final Unraveling.

## Storyboard (the defeat)

1. Vorath in Void Form over the chamber, the Final Unraveling charging, the screen tearing.
2. The four charge in quick cuts, one signature hit each: Vael's shield takes the void blast
   (`guard`), Ryn's Qi flurry, Lyra cycling all three elements, Silas out of the shadows.
3. Vorath staggers and unleashes the Unraveling anyway. Frank steps in, drops the merchant look,
   and holds it back.
4. All four strike together with Frank's light behind them. Freeze frame, Vorath cracks apart in
   light, the void collapses.

## Pieces

| # | Piece | Status |
|---|---|---|
| 1 | Painter (`hires.py`) + Vael as the style check (`build_vael_hd.py` -> `assets/movie/vael_hd.png`, preview `previews/hd_vael_v2.png`) | built 2026-11-10; Cory: "love the direction"; not committed |
| 2 | Ryn, Lyra, Silas at the same size (`build_party_hd.py` -> `ryn_hd.png`, `lyra_hd.png`, `silas_hd.png`; previews `previews/hd_<name>_v1.png`, lineup `previews/hd_party_strikes.png`) | built 2026-11-10; Cory: "heroes look great"; not committed |
| 3 | Vorath's Void Form + celestial Frank (`build_finale_cast.py` -> `vorath_hd.png` 7x 160x160 facing right, `frank_hd.png` 5x 160x128), the chamber (`build_chamber.py` -> `chamber.png`, 320x180, horizon y=128, vortex at 96,62). Previews `previews/hd_vorath_v1.png`, `hd_frank_v1.png`, `hd_chamber.png`; a mock of the final strike: `previews/hd_scene_mock.png` | built 2026-11-10; Cory: "go"; not committed |
| 4 | The music track (`vorath_fall` in `build_music.py`: D minor, 160 BPM, 1.5s bars, 26 bars; the shot times in `VorathFall.gd` moved onto its bar lines: 3.0 / 7.5 / 12.0 / 16.5 / 21.0 / 25.5 / 33.0, over at 44.0; the freeze lands at ~37.1s on the climb's top note and cuts the track) | built 2026-12-15 (Milestone 33); Cory judges by ear |
| 5 | The movie script: `scripts/cutscene/VorathFall.gd` (extends ActOneFinale), called from `Dungeon._play_ending()` before `ending.scene` (which now starts with `fade in 1`); **F10 previews it on any map** | built 2026-11-10, runs clean end to end (frames checked: `previews/fall_sheet_1.png`, `fall_sheet_2.png`, `fall_final_strike.png`); Cory watched it 2026-11-10: "movie looks good" |
| 6 | The epilogue (`EndingMovie.gd`) cut to ~32s: the void shot dropped (the defeat movie ends on it), three 3.5s kingdom shots with drifting parallax skylines and rising light, Verdance with Frank walking into the light in the same shot, then the title, four 2s credit lines and The End (frames: `previews/m33/epilogue.png`) | built 2026-12-15 (Milestone 33) |

Frames (eight per sheet, in order):
- Vael: ready, windup, leap, slash, impact, hold, guard, dash
- Ryn: ready, dash, jab, cross, kick, upper, palm, hold
- Lyra: ready, glide, raise, thrust, channel, unleash, hold, brace
- Silas: ready, dash, leap, slash_a, slash_b, plunge, impact, hold
- Vorath: loom_a, loom_b, charge, unleash, stagger, cracked, shatter
- Frank: descend, spread, ward, strain, bless

None of the new PNGs has a Godot `.import` yet (run one `--headless --editor --quit-after 20` pass
before the movie script loads them). In the mock, Vorath's frame sits at (10,-4) and the heroes'
frames at y=54 (feet on y=154).

Known rough spots to polish if there's budget: Vael's joints read as gold balls and his windup arm
crowds the helm; Ryn's fist flames are small; Silas is dark against a dark void (the chamber
background needs to be lighter behind him, or give him a red rim).

Changes from the storyboard: the heroes are in their final forms for the whole movie (the light
transfigures them in the first three seconds, from their real sprites), so the solo shots show them
too. Lines spoken: Vorath "You are too late. It is already written." / "ENOUGH."; Frank "Not this
one, Vorath. This one gets to live." (Claude's; Cory may want his own).
