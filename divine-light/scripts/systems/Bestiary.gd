class_name Bestiary
extends RefCounted

# The bestiary (Milestone 34; Cory: every enemy you've fought, with a small
# snapshot of the monster). Static data and logic, like Quests; the screen is
# scripts/menu/BestiaryScreen.gd.
#
# GameManager.bestiary (saved): enemy name -> {"hp": highest max HP seen,
# "defeated": how many fell}. Battle records every enemy when a fight starts
# (summoned adds too) and counts the fallen on a win. Everything else - where
# it lives, weaknesses, abilities in plain words - comes from the data here and
# in EnemyData, so a new enemy only needs a line in ENTRIES (and WHERE if it
# isn't in an encounter table).

const ELEMENTS := {"holy": "Holy", "fire": "Fire", "ice": "Ice", "lightning": "Lightning", "earth": "Earth"}

# Every enemy, in the order the game meets them.
const ENTRIES := [
	# the Forest Heartlands
	"Blighted Wolf", "Hollow Archer", "Shade Wisp", "Corrupted Farmer",
	# the Cathedral
	"Fallen Priest", "Cursed Paladin", "Shadow Acolyte", "Hollow Warden", "Fallen Guardian",
	# the Monastery
	"Corrupted Monk", "Berserk Warrior", "Iron Sentinel", "Sparring Master", "Corrupted Grandmaster",
	# the Observatory
	"Void Mage", "Astral Familiar", "Corrupted Scholar", "Void Sentinel", "Void Archmage",
	# the Underground Guild
	"Shadow Thief", "Venomous Cutthroat", "Hired Muscle", "Corrupted Enforcer", "Shadow Lord",
	# Act I odds and ends
	"Mimic", "Grey Fang", "Wreck Ghoul", "Cutpurse",
	# Nordveil
	"Frost Wraith", "Corrupted Knight", "Tundra Troll", "Blizzard Hawk",
	"Frost Warden", "Ice Knight", "Frozen Sovereign", "Snowmane",
	# Duskara
	"Sand Viper", "Dust Golem", "Scorched Mage", "Dune Marauder",
	"Blazing Sentinel", "Burning Tyrant", "Marauder Chief", "Dune Stalker",
	# Selavon
	"Sea Specter", "Coral Brute", "Tidal Witch", "Storm Gull",
	"First Mate", "Drowned Admiral", "Reef Horror",
	# Act III
	"Null Sentinel", "Unraveled Soul", "Entropy Shade", "Architect's Thrall",
	"Hollow Custodian", "Oathbreaker", "Grave Robber", "Vorath",
]

# Where an enemy lives, for the ones that aren't in an encounter table (or
# whose table doesn't tell the whole story).
const WHERE := {
	"Hollow Warden": "The Cathedral (Vael's escape)",
	"Fallen Guardian": "The Cathedral (boss)",
	"Sparring Master": "The Monastery (Ryn's escape)",
	"Corrupted Grandmaster": "The Monastery (boss)",
	"Void Sentinel": "The Observatory (Lyra's escape)",
	"Void Archmage": "The Observatory (boss)",
	"Corrupted Enforcer": "The Underground Guild (Silas's escape)",
	"Shadow Lord": "The Underground Guild (boss)",
	"Shadow Thief": "The Underground Guild; the Shadow Lord's summons",
	"Mimic": "Hiding among the chests of the Act I dungeons",
	"Grey Fang": "Forest Heartlands (side quest)",
	"Wreck Ghoul": "Forest Heartlands (side quest)",
	"Cutpurse": "Forest Heartlands (side quest)",
	"Frost Warden": "The Frozen Citadel (guards the stairs)",
	"Ice Knight": "Summoned by the Frozen Sovereign",
	"Frozen Sovereign": "The Frozen Citadel (boss)",
	"Snowmane": "The Northern Tundra (side quest)",
	"Blazing Sentinel": "The Sunken Sanctum (guards the stairs)",
	"Burning Tyrant": "The Sunken Sanctum (boss)",
	"Marauder Chief": "The Duskara Wastes (side quest)",
	"Dune Stalker": "The Duskara Wastes (side quest)",
	"First Mate": "The Drowned Fortress (guards the stairs)",
	"Drowned Admiral": "The Drowned Fortress (boss)",
	"Reef Horror": "The Selavon Coast (side quest)",
	"Hollow Custodian": "The Blighted Reach (the portal key)",
	"Oathbreaker": "The Blighted Reach (side quest)",
	"Grave Robber": "The Blighted Reach (side quest)",
	"Vorath": "The heart of the Blighted Maw",
}

# What the kit can't say: mechanics that live in Battle.gd.
const NOTES := {
	"Vorath": ["Can't be stunned.",
			"Phase 2: immune to a different element every turn.",
			"Phase 3: begins the Final Unraveling - four turns to finish him."],
	"Mimic": ["Looks just like a chest. Two teeth poke out of the seam."],
}


# The list is narrower than the enemy window's names; the kit's "short" name
# covers most, these the rest.
const LIST_NAMES := {"Venomous Cutthroat": "Cutthroat"}


static func list_name(enemy_name: String) -> String:
	return LIST_NAMES.get(enemy_name, String(EnemyData.kit(enemy_name).get("short", enemy_name)))


static func number(enemy_name: String) -> int:
	return ENTRIES.find(enemy_name) + 1


static func is_seen(enemy_name: String) -> bool:
	return GameManager.bestiary.has(enemy_name)


static func seen_count() -> int:
	return ENTRIES.filter(func(n: String) -> bool: return is_seen(n)).size()


# ------------------------------------------------------------ recording

## A fight started (or an add was summoned): note every enemy and its HP.
static func record(enemies: Array) -> void:
	for e: Combatant in enemies:
		_note(e.display_name, e.max_hp)


## A fight was won: count the fallen.
static func record_win(enemies: Array) -> void:
	for e: Combatant in enemies:
		if not e.is_alive() or e.hp <= 0:
			_note(e.display_name, e.max_hp)
			GameManager.bestiary[e.display_name]["defeated"] = int(GameManager.bestiary[e.display_name].get("defeated", 0)) + 1


static func _note(enemy_name: String, hp: int) -> void:
	var entry: Dictionary = GameManager.bestiary.get(enemy_name, {"hp": 0, "defeated": 0})
	entry["hp"] = maxi(int(entry.get("hp", 0)), hp)
	GameManager.bestiary[enemy_name] = entry


# ------------------------------------------------------------ describing

## Where the enemy lives: WHERE, else every area whose encounters include it.
static func where(enemy_name: String) -> String:
	if WHERE.has(enemy_name):
		return WHERE[enemy_name]
	var places: Array = []
	for location: String in EnemyData.ENCOUNTER_TABLES:
		for group: Array in EnemyData.ENCOUNTER_TABLES[location]:
			if group.any(func(d: Dictionary) -> bool: return d["name"] == enemy_name):
				var place := GameManager.location_name(location)
				if place not in places:
					places.append(place)
				break
	if places.is_empty():
		return "?"
	for i in range(1, places.size()):  # "The Northern Tundra and the Frozen Citadel"
		if places[i].begins_with("The "):
			places[i] = "the " + places[i].substr(4)
	return " and ".join(places)


## Weak / immune elements and other defensive quirks, as short lines.
static func defenses(enemy_name: String) -> Dictionary:
	var kit := EnemyData.kit(enemy_name)
	var notes: Array = []
	if kit.has("random_immune"):
		var n := int(kit["random_immune"])
		notes.append("Shrugs off %s random element%s each battle." % ["one" if n == 1 else str(n), "" if n == 1 else "s"])
	if kit.has("immune_from_phase"):
		notes.append("Turns immune to one element later in the fight.")
	if not kit.get("aura", []).is_empty():
		notes.append("Its element shifts every time it casts." + (" Weak to whatever beats it." if kit.get("aura_weakness", false) else ""))
	if kit.has("counter_from_phase"):
		notes.append("Counters every physical attack in its last phase.")
	return {
		"weak": kit.get("weak", []).map(func(e: String) -> String: return ELEMENTS.get(e, e)),
		"immune": kit.get("immune", []).map(func(e: String) -> String: return ELEMENTS.get(e, e)),
		"notes": notes,
	}


## What it does, in plain words: its attack's quirks, then each ability.
static func abilities(enemy_name: String) -> Array:
	var kit := EnemyData.kit(enemy_name)
	var lines: Array = []
	var atk: Dictionary = kit.get("attack", {})
	if atk.has("hits_max"):
		lines.append("Attacks %d-%d times a turn." % [int(atk.get("hits", 1)), int(atk["hits_max"])])
	elif int(atk.get("hits", 1)) > 1:
		lines.append("Attacks %s a turn." % ("twice" if int(atk["hits"]) == 2 else "%d times" % int(atk["hits"])))
	if int(kit.get("actions", 1)) > 1:
		var times := "twice" if int(kit["actions"]) == 2 else "%d times" % int(kit["actions"])
		lines.append("Acts %s a round%s." % [times, " in phase 1" if int(kit.get("actions_max_phase", 99)) == 0 else ""])
	match String(atk.get("target", "")):
		"back_row": lines.append("Goes after the back row.")
		"front_row": lines.append("Goes after the front row.")
	var on_hit: Array = []
	if atk.has("poison_chance"):
		on_hit.append("always poison" if int(atk["poison_chance"]) >= 100 else "can poison")
	if atk.has("burn_chance"):
		on_hit.append("can burn")
	if atk.has("bleed_chance"):
		on_hit.append("can cause bleeding")
	if atk.has("stun_chance"):
		on_hit.append("can stun")
	if atk.has("random_status"):
		on_hit.append("can poison, silence, lower DEF or stun")
	if not on_hit.is_empty():
		lines.append("Its blows %s." % " and ".join(on_hit))
	if atk.has("steal"):
		lines.append("Steals items (you get them back if you win).")
	if atk.has("berserk"):
		lines.append("In a frenzy it sometimes hits its own side.")
	var seen: Array = []
	for ability: Dictionary in kit.get("abilities", []):
		var key := "%s/%s" % [ability.get("name", ""), ability.get("kind", "")]
		if key in seen:
			continue  # the same move listed again for a later phase
		seen.append(key)
		lines.append("%s: %s" % [ability.get("name", "?"), _ability_text(ability)])
	if NOTES.has(enemy_name):
		lines.append_array(NOTES[enemy_name])
	if lines.is_empty():
		lines.append("Just attacks.")
	return lines


static func _ability_text(a: Dictionary) -> String:
	var element := _element_word(String(a.get("palette", "")))
	var text := ""
	match String(a.get("kind", "")):
		"charge": text = "winds up, then a heavy blow next turn"
		"charge_all": text = "charges up, then strikes everyone next turn (Defend halves it)"
		"magic_single": text = "%s magic on one hero" % element if element != "" else "a spell on one hero"
		"magic_all": text = "%s magic on the whole party" % element if element != "" else "magic on the whole party"
		"party_def_down": text = "lowers the party's DEF"
		"party_agi_down": text = "slows the whole party"
		"ally_atk_up": text = "raises its allies' attack"
		"self_def_up": text = "raises its own DEF"
		"counter_stance": text = "strikes back at physical attacks for a few rounds"
		"silence": text = "stops one hero using skills for a turn"
		"aura_bolt": text = "a spell in its current element"
		"aura_storm": text = "hits everyone in its current element"
		"dot_strike": text = "a hit that poisons and causes bleeding"
		"summon": text = "calls for help"
		"drain_mp": text = "drains MP (or Ryn's Qi) to heal itself"
		"heal_allies": text = "heals its side"
		"freeze": text = "ice that freezes a hero solid for a round"
		"burn_row": text = "fire on the front row that leaves them burning"
		"burn_all": text = "fire on everyone that leaves them burning"
		"multi_strike": text = "%d blows on random heroes" % int(a.get("hits", 3))
		"absorb": text = "swallows its allies to grow stronger"
		_: text = "a special move"
	if a.has("stun_chance") and String(a.get("kind", "")) != "dot_strike":
		text += ", can paralyze"
	var when: Array = []
	if a.has("every") and int(a["every"]) > 1:
		when.append("every %s turn" % _ordinal(int(a["every"])))
	if a.has("phase"):
		when.append("phase %d" % (int(a["phase"]) + 1))
	if not when.is_empty():
		text += " (%s)" % ", ".join(when)
	return text[0].to_upper() + text.substr(1) + "."


static func _element_word(palette: String) -> String:
	match palette:
		"fire": return "fire"
		"ice": return "ice"
		"lightning": return "lightning"
		"earth": return "earth"
		"holy": return "holy"
		"debuff", "arcane", "shadow": return "dark"
	return ""


static func _ordinal(n: int) -> String:
	match n:
		2: return "2nd"
		3: return "3rd"
	return "%dth" % n


## The enemy's battle sprite, idle frame (the sheet's left half), or null.
static func snapshot(enemy_name: String) -> Texture2D:
	var path := "res://assets/sprites/enemies/%s.png" % enemy_name.to_lower().replace(" ", "_")
	if not ResourceLoader.exists(path):
		return null
	var tex: Texture2D = load(path)
	var atlas := AtlasTexture.new()
	atlas.atlas = tex
	atlas.region = Rect2(0, 0, tex.get_width() / 2.0, tex.get_height())
	return atlas


# ------------------------------------------------------------ older saves

## A save from before the bestiary: fill in what it proves was fought -
## bosses and stair guards it beat, hunts its quests are past, and the
## regular enemies of every area it explored. HP is the area's numbers.
static func backfill() -> void:
	var battle_consts: Dictionary = load("res://scripts/battle/Battle.gd").get_script_constant_map()
	var location_bosses: Dictionary = battle_consts["LOCATION_BOSSES"]
	var dungeons: Dictionary = load("res://scripts/dungeon/Dungeon.gd").get_script_constant_map()["DUNGEONS"]
	for location: String in GameManager.defeated_bosses:
		if not GameManager.defeated_bosses[location]:
			continue
		var data: Dictionary = {}
		if location_bosses.has(location):
			data = EnemyData.BOSSES.get(location_bosses[location], {})
		else:
			var base := GameManager.base_location(location)
			var floor_index := 0
			if base != location:
				floor_index = int(location.substr(base.length() + 2))
			var dungeon: Dictionary = dungeons.get(base, {})
			if dungeon.get("guards", {}).has(floor_index):
				data = dungeon["guards"][floor_index]
			elif dungeon.has("boss") and floor_index == int(dungeon.get("floors", 1)) - 1:
				data = EnemyData.BOSSES.get(dungeon["boss"], {})
		if not data.is_empty():
			_backfill_one(data, location, true, true, battle_consts)
	for hunt: String in Quests.HUNTS:
		var quest := Quests.hunt_quest(hunt)
		if quest == "":
			continue
		var steps: Array = Quests.QUESTS[quest]["steps"]
		var at := -1
		for i in steps.size():
			if steps[i].get("hunt", "") == hunt:
				at = i
		if Quests.stage(quest) > at:
			_backfill_one(Quests.HUNTS[hunt]["enemy"], Quests.HUNTS[hunt].get("region", "overworld"), true, false, battle_consts)
	for location: String in GameManager.explored:
		var base := GameManager.base_location(location)
		for group: Array in EnemyData.ENCOUNTER_TABLES.get(base, []):
			for data: Dictionary in group:
				_backfill_one(data, base, false, false, battle_consts)


static func _backfill_one(data: Dictionary, location: String, beaten: bool, boss: bool, battle_consts: Dictionary) -> void:
	var scale: Vector2 = EnemyData.AREA_SCALE.get(GameManager.base_location(location), Vector2.ONE)
	var hp := float(data["hp"]) * scale.x
	if boss and scale.x > 1.0:
		var tough: Vector2 = battle_consts["VORATH_TOUGHEN"] if data["name"] == "Vorath" else battle_consts["BOSS_TOUGHEN"]
		hp *= tough.x
	_note(data["name"], roundi(hp))
	if beaten:
		var entry: Dictionary = GameManager.bestiary[data["name"]]
		entry["defeated"] = maxi(1, int(entry.get("defeated", 0)))
