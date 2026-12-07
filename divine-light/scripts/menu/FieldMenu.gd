class_name FieldMenu
extends CanvasLayer

# Items and healing magic outside of battle (Cory, 2026-12-06: "I'd like to
# use a healing potion or a healing skill when not in combat"). Opened from the
# pause menu's Items / Magic. Left: what can be used; right: the party. A picks
# the item or spell, then (for one ally) the target; B steps back, then closes.
#
#   await FieldMenu.open(self, "items").closed     # or "magic"
#
# Uses the battle's own numbers (Battle.ITEM_DEFS / CLASS_SKILLS): a heal is
# power + spirit, as in battle (buffs are 0 out of battle).

signal closed

const GOLD := Color(0.91, 0.77, 0.35)
const GREY := Color(0.63, 0.61, 0.72)
const DIM := Color(0.42, 0.40, 0.50)
const ITEM_EFFECTS := ["item_heal", "item_full_restore", "item_restore_mp", "item_revive"]
const SKILL_EFFECTS := ["heal", "heal_all", "resurrect"]
const ROWS := 12
const PARTY_ROW_H := 32

var _mode := "items"
var _entries: Array = []         # [{name, def, caster (Combatant or null), cost_text}]
var _index := 0
var _scroll := 0
var _target := -1                # >= 0 while choosing who
var _opened_frame := 0
var _was_paused := false
var _battle: Dictionary
var _list := Panel.new()
var _party_panel := Panel.new()
var _info := Label.new()
var _row_labels: Array = []
var _cost_labels: Array = []
var _party_rows: Array = []      # name labels, the cursor's targets
var _party_stats: Array = []     # [hp label, mp label]
var _cursor := MenuCursor.new()


static func open(from: Node, mode: String) -> FieldMenu:
	var menu := FieldMenu.new()
	menu._mode = mode
	from.get_tree().current_scene.add_child(menu)
	return menu


func _ready() -> void:
	layer = 20
	process_mode = Node.PROCESS_MODE_ALWAYS
	_was_paused = get_tree().paused
	get_tree().paused = true
	_opened_frame = Engine.get_process_frames()
	_battle = load("res://scripts/battle/Battle.gd").get_script_constant_map()
	var bg := ColorRect.new()
	bg.color = Color(0, 0, 0, 0.55)
	bg.size = Vector2(320, 180)
	add_child(bg)
	_list.position = Vector2(4, 4)
	_list.size = Vector2(160, 136)
	add_child(_list)
	var title := _label(_list, "Items" if _mode == "items" else "Magic", Vector2(8, 4), 140)
	title.modulate = GOLD
	for i in ROWS:
		_row_labels.append(_label(_list, "", Vector2(8, 16 + i * 10), 110))
		_cost_labels.append(_label(_list, "", Vector2(100, 16 + i * 10), 52, HORIZONTAL_ALIGNMENT_RIGHT))
	_party_panel.position = Vector2(168, 4)
	_party_panel.size = Vector2(148, 8 + PARTY_ROW_H * GameManager.party.size())
	add_child(_party_panel)
	for i in GameManager.party.size():
		var y := 4.0 + i * PARTY_ROW_H
		_party_rows.append(_label(_party_panel, "", Vector2(8, y), 132))
		var hp := _label(_party_panel, "", Vector2(18, y + 10), 122)
		var mp := _label(_party_panel, "", Vector2(18, y + 19), 122)
		_party_stats.append([hp, mp])
	var info_box := Panel.new()
	info_box.position = Vector2(4, 144)
	info_box.size = Vector2(312, 32)
	add_child(info_box)
	_info.position = Vector2(8, 4)
	_info.size = Vector2(296, 24)
	_info.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	info_box.add_child(_info)
	add_child(_cursor)
	_build_entries()
	_refresh()


func _label(parent: Control, text: String, pos: Vector2, width: float, align := HORIZONTAL_ALIGNMENT_LEFT) -> Label:
	var label := Label.new()
	label.text = text
	label.position = pos
	label.size = Vector2(width, 10)
	label.horizontal_alignment = align
	parent.add_child(label)
	return label


# ---------------------------------------------------------------- data

func _build_entries() -> void:
	_entries = []
	if _mode == "items":
		var defs: Dictionary = _battle["ITEM_DEFS"]
		for item in defs:
			if defs[item]["effect"] in ITEM_EFFECTS and int(GameManager.inventory.get(item, 0)) > 0:
				_entries.append({"name": item, "def": defs[item], "caster": null,
						"cost_text": "x%d" % int(GameManager.inventory[item])})
	else:
		var skills: Dictionary = _battle["CLASS_SKILLS"]
		for member in GameManager.party:
			for skill in skills.get(member.char_class, []):
				if skill["effect"] in SKILL_EFFECTS and member.level >= int(skill["min_level"]):
					var cost := _cost(member, skill)
					_entries.append({"name": skill["name"], "def": skill, "caster": member,
							"cost_text": ("%dQi" if skill["cost_type"] == "qi" else "%dMP") % cost})
	_index = clampi(_index, 0, maxi(0, _entries.size() - 1))


## A skill's cost for this caster, with the set discounts battle applies.
func _cost(member: Combatant, skill: Dictionary) -> int:
	var cost := int(skill["cost"])
	if skill["cost_type"] == "mp" and member.char_class == "Lyra" and Equipment.has_set_bonus(member, "cosmic_conduit"):
		cost = maxi(1, roundi(cost * 0.75))
	return cost


func _can_pay(member: Combatant, skill: Dictionary) -> bool:
	if member.is_ko:
		return false
	var cost := _cost(member, skill)
	return member.qi >= cost if skill["cost_type"] == "qi" else member.mp >= cost


func _spirit(member: Combatant) -> float:
	if member.char_class == "Lyra":
		return member.int_stat
	return (member.atk + member.int_stat) / 2.0


func _needs_target(def: Dictionary) -> bool:
	return def["effect"] in ["item_heal", "item_full_restore", "item_restore_mp", "item_revive", "heal"]


# ---------------------------------------------------------------- drawing

func _refresh() -> void:
	_scroll = clampi(_scroll, maxi(0, _index - ROWS + 1), _index)
	for r in ROWS:
		var i := _scroll + r
		var shown := i < _entries.size()
		_row_labels[r].visible = shown
		_cost_labels[r].visible = shown
		if not shown:
			continue
		var e: Dictionary = _entries[i]
		_row_labels[r].text = "  " + String(e["name"])
		_cost_labels[r].text = e["cost_text"]
		var usable: bool = e["caster"] == null or _can_pay(e["caster"], e["def"])
		_row_labels[r].modulate = Color.WHITE if usable else DIM
	for i in GameManager.party.size():
		var m: Combatant = GameManager.party[i]
		_party_rows[i].text = "  %s%s" % [m.display_name, "  (fallen)" if m.is_ko else ""]
		_party_rows[i].modulate = DIM if m.is_ko else Color.WHITE
		_party_stats[i][0].text = "HP %d/%d" % [m.hp, m.max_hp]
		if m.max_qi > 0:
			_party_stats[i][1].text = "Qi %d/%d" % [m.qi, m.max_qi]
		elif m.max_mp > 0:
			_party_stats[i][1].text = "MP %d/%d" % [m.mp, m.max_mp]
		else:
			_party_stats[i][1].text = ""
	if _entries.is_empty():
		_row_labels[0].visible = true
		_row_labels[0].text = "  Nothing to use." if _mode == "items" else "  No healing magic yet."
		_row_labels[0].modulate = DIM
		_cursor.target = null
		if _info.text == "":
			_info.text = "B: back"
		return
	if _target >= 0:
		_cursor.target = _party_rows[_target]
	else:
		_cursor.target = _row_labels[_index - _scroll]


func _describe(e: Dictionary) -> String:
	var def: Dictionary = e["def"]
	if e["caster"] == null:
		return ShopMenu.ITEM_TEXT.get(e["name"], "").replace(" (In battle.)", "")
	var who: Combatant = e["caster"]
	match def["effect"]:
		"heal": return "%s heals one ally for about %d HP." % [who.display_name, int(def["power"]) + roundi(_spirit(who))]
		"heal_all": return "%s heals everyone for about %d HP." % [who.display_name, int(def["power"]) + roundi(_spirit(who))]
		"resurrect": return "%s revives the fallen ally with the most max HP." % who.display_name
	return ""


# ---------------------------------------------------------------- input

func _process(_delta: float) -> void:
	if Engine.get_process_frames() == _opened_frame:
		return
	if _target >= 0:
		_target_input()
		return
	if not _entries.is_empty() and (UiInput.nav(&"down") or UiInput.nav(&"up")):
		Sfx.play("menu_move")
		_index = posmod(_index + (1 if UiInput.nav(&"down") else -1), _entries.size())
		_info.text = _describe(_entries[_index])
		_refresh()
	elif not _entries.is_empty() and Input.is_action_just_pressed("confirm"):
		_choose()
	elif Input.is_action_just_pressed("cancel"):
		Sfx.play("menu_cancel")
		_close()


func _target_input() -> void:
	var n := GameManager.party.size()
	if UiInput.nav(&"down") or UiInput.nav(&"up"):
		Sfx.play("menu_move")
		_target = posmod(_target + (1 if UiInput.nav(&"down") else -1), n)
		_refresh()
	elif Input.is_action_just_pressed("confirm"):
		_use(_entries[_index], GameManager.party[_target])
	elif Input.is_action_just_pressed("cancel"):
		Sfx.play("menu_cancel")
		_target = -1
		_refresh()


func _choose() -> void:
	var e: Dictionary = _entries[_index]
	if e["caster"] != null and not _can_pay(e["caster"], e["def"]):
		Sfx.play("menu_cancel")
		_info.text = "%s has fallen." % e["caster"].display_name if e["caster"].is_ko else "Not enough %s." % ("Qi" if e["def"]["cost_type"] == "qi" else "MP")
		return
	Sfx.play("menu_confirm")
	if _needs_target(e["def"]):
		_target = 0
		_info.text = "Use %s on whom?" % e["name"]
		_refresh()
	else:
		_use(e, null)


## Applies one item or spell. Refuses (with a reason) when it would do nothing,
## so nothing is wasted.
func _use(e: Dictionary, target: Combatant) -> void:
	var def: Dictionary = e["def"]
	var power := int(def["power"])
	var caster: Combatant = e["caster"]
	var result := ""
	match def["effect"]:
		"item_heal", "heal":
			var amount := power
			if caster != null:
				amount = power + roundi(_spirit(caster))
				if caster.char_class == "Ryn" and Equipment.has_set_bonus(caster, "storm_dragon"):
					amount = roundi(amount * 1.3)
			if target.is_ko or target.hp >= target.max_hp:
				_refuse("%s %s." % [target.display_name, "has fallen" if target.is_ko else "is already at full HP"])
				return
			var healed := mini(amount, target.max_hp - target.hp)
			target.hp += healed
			result = "%s restored %d HP." % [target.display_name, healed]
		"item_full_restore":
			if target.is_ko or (target.hp >= target.max_hp and target.mp >= target.max_mp):
				_refuse("%s %s." % [target.display_name, "has fallen" if target.is_ko else "is already fully restored"])
				return
			target.hp = target.max_hp
			target.mp = target.max_mp
			result = "%s is fully restored." % target.display_name
		"item_restore_mp":
			if target.is_ko or target.max_mp <= 0 or target.mp >= target.max_mp:
				_refuse("%s %s." % [target.display_name, "has fallen" if target.is_ko else "doesn't need MP"])
				return
			var restored := mini(power, target.max_mp - target.mp)
			target.mp += restored
			result = "%s restored %d MP." % [target.display_name, restored]
		"item_revive":
			if not target.is_ko:
				_refuse("%s hasn't fallen." % target.display_name)
				return
			target.is_ko = false
			target.hp = maxi(1, target.max_hp * power / 100)
			result = "%s is back on their feet." % target.display_name
		"heal_all":
			var anyone := false
			for m in GameManager.party:
				if not m.is_ko and m.hp < m.max_hp:
					anyone = true
			if not anyone:
				_refuse("Everyone is already at full HP.")
				return
			var amount := power + roundi(_spirit(caster))
			for m in GameManager.party:
				if not m.is_ko:
					m.hp = mini(m.max_hp, m.hp + amount)
			result = "Everyone restored up to %d HP." % amount
		"resurrect":
			var fallen: Array = GameManager.party.filter(func(c: Combatant) -> bool: return c.is_ko)
			if fallen.is_empty():
				_refuse("No one has fallen.")
				return
			fallen.sort_custom(func(a, b): return a.max_hp > b.max_hp)
			var who: Combatant = fallen[0]
			who.is_ko = false
			who.hp = who.max_hp if Equipment.has_set_bonus(caster, "divine_champion") else who.max_hp / 2
			result = "%s rises again." % who.display_name
	# Pay for it.
	if caster == null:
		var left := int(GameManager.inventory.get(e["name"], 0)) - 1
		if left <= 0:
			GameManager.inventory.erase(e["name"])
		else:
			GameManager.inventory[e["name"]] = left
		Sfx.play("item")
	else:
		if def["cost_type"] == "qi":
			caster.qi -= _cost(caster, def)
		else:
			caster.mp -= _cost(caster, def)
		Sfx.play("heal")
	_target = -1
	_build_entries()
	_info.text = result
	_refresh()


func _refuse(reason: String) -> void:
	Sfx.play("menu_cancel")
	_info.text = reason


func _close() -> void:
	get_tree().paused = _was_paused
	closed.emit()
	queue_free()
