class_name Combatant

const MAX_LEVEL: int = 35
const LEVEL_GAINS: Dictionary = {
	"Vael":  {"hp": 25, "mp":  8, "atk": 3, "def": 4, "int": 3, "agi": 2, "res": 3},
	"Ryn":   {"hp": 17, "mp":  0, "atk": 6, "def": 2, "int": 1, "agi": 4, "res": 2},
	"Lyra":  {"hp": 11, "mp": 15, "atk": 1, "def": 1, "int": 7, "agi": 3, "res": 3},
	"Silas": {"hp": 14, "mp":  9, "atk": 4, "def": 2, "int": 1, "agi": 5, "res": 2},
}

var display_name: String
var hp: int
var max_hp: int
var mp: int = 0
var max_mp: int = 0
var qi: int = 0
var max_qi: int = 0
var atk: int
var defense: int
var int_stat: int = 0
var res_stat: int = 0
var agi: int
var level: int = 1
var xp: int = 0
var xp_to_next: int = 100
var xp_reward: int = 0
var char_class: String = ""
var is_enemy: bool = false
var is_ko: bool = false
var is_stunned: bool = false
var stun_rounds: int = 0
var mastered_sets: Array = []  # set ids whose bonus this hero keeps for good (2026-10-25)
var stun_guard: int = 0  # bosses: own turns left shrugging off stuns after one lands (playtest pass)
var defending: bool = false
var def_buff: int = 0
var def_buff_rounds: int = 0
var atk_buff: int = 0
var atk_buff_rounds: int = 0
var agi_debuff: int = 0
var agi_debuff_rounds: int = 0
var taunt_rounds: int = 0
var sanctuary: bool = false
var stance: String = "Fire"
var burn_rounds: int = 0
var burn_power: int = 0
var poison_rounds: int = 0
var poison_power: int = 0
var bleed_rounds: int = 0
var bleed_power: int = 0
var evasion_rounds: int = 0
var hidden_rounds: int = 0  # untargetable (Shadow Walker's Vanish, 23a)
var accuracy_debuff_rounds: int = 0
var row: String = "front"
var queued_action: String = ""
var queued_skill: Dictionary = {}
var queued_target: int = 0
var is_boss: bool = false
var boss_phase: int = 0
var phase_hp_thresholds: Array = []
# Enemy behavior (Milestone 20a), filled from EnemyData's kit for its name.
var abilities: Array = []
var attack_mods: Dictionary = {}
var weak: Array = []
var turns_taken: int = 0
var charging: Dictionary = {}  # the telegraphed ability it will unleash next turn
# Milestone 20b: a counter stance (rounds left; hits back at physical attacks),
# the boss phase from which it's always countering (-1 = never), and extra
# actions per round (up to boss phase extra_actions_max_phase).
var counter_rounds: int = 0
var counter_from_phase: int = -1
var extra_actions: int = 0
var extra_actions_max_phase: int = 99
# Milestone 20c: Silence (the member's next turn can't use skills), an
# elemental aura that cycles each time it casts (aura_cycle / aura_index; with
# aura_weakness it's weak to whatever beats its current aura), and elements
# it's immune to (a boss can gain one from boss phase immune_from_phase).
var silence_rounds: int = 0
var aura_cycle: Array = []
var aura_index: int = 0
var aura_weakness: bool = false
var immune: Array = []
var immune_from_phase: int = -1
# Milestone 20d: items this enemy has stolen (recovered on victory), whether it
# was summoned mid-fight (adds flee when their summoner falls and give no XP),
# and the turn it last summoned.
var stolen: Array = []
var summoned: bool = false
var last_summon_turn: int = -99
var equipment: Dictionary = {"weapon": "", "armor": "", "helmet": "", "gloves": "", "accessory": ""}


func _init(p_name: String, p_hp: int, p_atk: int, p_def: int, p_agi: int,
		p_enemy: bool = false, p_mp: int = 0, p_class: String = "", p_int: int = 0, p_res: int = 0) -> void:
	display_name = p_name
	hp = p_hp
	max_hp = p_hp
	mp = p_mp
	max_mp = p_mp
	atk = p_atk
	defense = p_def
	agi = p_agi
	int_stat = p_int
	res_stat = p_res
	is_enemy = p_enemy
	char_class = p_class
	if p_class == "Ryn":
		max_qi = 6
		qi = 0


## The element of its current aura, or "" if it has none.
func aura() -> String:
	return "" if aura_cycle.is_empty() else String(aura_cycle[aura_index % aura_cycle.size()])


## Statuses, buffs and stances of the moment end with the battle (they used
## to carry into the next fight: a hero stunned or poisoned as the last enemy
## fell lost their first turn or kept ticking there). Lyra's stance and the
## row stay - those are choices, not effects.
func clear_battle_state() -> void:
	is_stunned = false
	stun_rounds = 0
	defending = false
	def_buff = 0
	def_buff_rounds = 0
	atk_buff = 0
	atk_buff_rounds = 0
	agi_debuff = 0
	agi_debuff_rounds = 0
	taunt_rounds = 0
	sanctuary = false
	burn_rounds = 0
	burn_power = 0
	poison_rounds = 0
	poison_power = 0
	bleed_rounds = 0
	bleed_power = 0
	evasion_rounds = 0
	hidden_rounds = 0
	accuracy_debuff_rounds = 0
	silence_rounds = 0


func is_alive() -> bool:
	return not is_ko


func receive_damage(dmg: int) -> void:
	hp = maxi(0, hp - dmg)
	if hp == 0:
		is_ko = true


func gain_xp(amount: int) -> bool:
	xp += amount
	var leveled := false
	while xp >= xp_to_next:
		xp -= xp_to_next
		var before := level
		level_up()
		leveled = leveled or level > before  # nothing at the level cap
	return leveled


func level_up() -> void:
	if level >= MAX_LEVEL:
		return
	level += 1
	xp_to_next = roundi(100.0 * pow(float(level), 1.5))
	var g: Dictionary = LEVEL_GAINS.get(char_class, {})
	max_hp   += g.get("hp",  0)
	max_mp   += g.get("mp",  0)
	atk      += g.get("atk", 0)
	defense  += g.get("def", 0)
	int_stat += g.get("int", 0)
	res_stat += g.get("res", 0)
	agi      += g.get("agi", 0)
	if not is_ko:  # a fallen hero stays down (and at 0 HP) until revived
		hp = max_hp
		mp = max_mp


func level_down() -> void:
	if level <= 1:
		return
	var g: Dictionary = LEVEL_GAINS.get(char_class, {})
	max_hp   -= g.get("hp",  0)
	max_mp   -= g.get("mp",  0)
	atk      -= g.get("atk", 0)
	defense  -= g.get("def", 0)
	int_stat -= g.get("int", 0)
	res_stat -= g.get("res", 0)
	agi      -= g.get("agi", 0)
	level -= 1
	xp_to_next = roundi(100.0 * pow(float(level), 1.5))
	hp = mini(hp, max_hp)
	mp = mini(mp, max_mp)


func to_save_dict() -> Dictionary:
	return {
		"display_name": display_name,
		"char_class": char_class,
		"level": level,
		"xp": xp,
		"xp_to_next": xp_to_next,
		"hp": hp,
		"max_hp": max_hp,
		"mp": mp,
		"max_mp": max_mp,
		"qi": qi,
		"max_qi": max_qi,
		"atk": atk,
		"defense": defense,
		"int_stat": int_stat,
		"res_stat": res_stat,
		"agi": agi,
		"row": row,
		"stance": stance,
		"is_ko": is_ko,
		"equipment": equipment.duplicate(),
		"mastered_sets": mastered_sets.duplicate(),
	}


func load_save_dict(data: Dictionary) -> void:
	level = int(data.get("level", level))
	xp = int(data.get("xp", xp))
	xp_to_next = int(data.get("xp_to_next", xp_to_next))
	hp = int(data.get("hp", hp))
	max_hp = int(data.get("max_hp", max_hp))
	mp = int(data.get("mp", mp))
	max_mp = int(data.get("max_mp", max_mp))
	qi = int(data.get("qi", qi))
	max_qi = int(data.get("max_qi", max_qi))
	atk = int(data.get("atk", atk))
	defense = int(data.get("defense", defense))
	int_stat = int(data.get("int_stat", int_stat))
	res_stat = int(data.get("res_stat", res_stat))
	agi = int(data.get("agi", agi))
	row = String(data.get("row", row))
	stance = String(data.get("stance", stance))
	is_ko = bool(data.get("is_ko", is_ko))
	var saved_equipment: Dictionary = data.get("equipment", {})
	for slot in equipment.keys():
		equipment[slot] = String(saved_equipment.get(slot, ""))
	mastered_sets = []
	for set_id in data.get("mastered_sets", []):
		mastered_sets.append(String(set_id))
	Equipment.update_mastery(self)  # older saves: a set worn complete counts
