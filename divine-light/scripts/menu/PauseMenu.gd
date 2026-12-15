class_name PauseMenu
extends CanvasLayer

# Milestone 17c's pause / main menu: B (cancel) or Start on the overworld or in
# a dungeon (Player.gd). Pauses the tree while open; this layer runs anyway
# (process_mode Always in the scene). Left: a party summary, FF-style. Right:
# commands - Items / Magic (FieldMenu: potions and healing spells out of
# battle, 2026-12-06), Equip (the Milestone 15 screen, which reopens this menu when it
# closes), Map (MapScreen, over this menu), Quests (QuestLog, 24), Bestiary (34), Save (22a: only on the overworld -
# never in a dungeon) and Close.
# Formation and Settings (Milestone 32) open their own screens over this one.

const CLASS_TITLES := {
	"Vael": "Templar",
	"Ryn": "Martial Artist",
	"Lyra": "Invoker",
	"Silas": "Assassin",
}
const GREY := Color(0.63, 0.61, 0.72)
const BAR_TRACK := Color(0.16, 0.15, 0.22)
const HP_GREEN := Color(0.3, 0.9, 0.3)
const MP_BLUE := Color(0.43, 0.55, 1.0)
const ROW_H := 42.0

var _index := 0
var _player: Node2D = null
var _opened_frame := 0
var _cursor := MenuCursor.new()

@onready var _options: Array = $CommandWindow/Options.get_children()
@onready var _party_window: Panel = $PartyWindow


## Opens the menu over the current map and pauses the game. `player` is where
## the map resumes from if a screen like Equip is opened from the menu.
static func open(player: Node2D, start_index: int = 0) -> void:
	# Only ever one: a second menu read the same presses, so one Potion healed
	# twice and one Save wrote twice.
	if player.get_tree().get_first_node_in_group("pause_menu") != null:
		return
	var menu: PauseMenu = load("res://scenes/menu/PauseMenu.tscn").instantiate()
	menu.add_to_group("pause_menu")
	menu._player = player
	menu._index = start_index
	player.get_tree().current_scene.add_child(menu)
	player.get_tree().paused = true


func _ready() -> void:
	_opened_frame = Engine.get_process_frames()
	# Saving from the menu is an overworld thing (Cory's call, 22a); towns
	# have their inns, dungeons and battles have only autosaves.
	var can_save := get_tree().current_scene is Region  # any overworld map (25a)
	if not can_save:
		var save_option := $CommandWindow/Options/Save
		$CommandWindow/Options.remove_child(save_option)
		save_option.queue_free()
		_options = $CommandWindow/Options.get_children()
	else:
		$CommandWindow.size.y += 10
	add_child(_cursor)
	for i in GameManager.party.size():
		_add_party_row(GameManager.party[i], 5.0 + i * ROW_H)
	_cursor.target = _options[_index]
	# Gold under the commands (Milestone 20a).
	var gold_box := Panel.new()
	gold_box.position = Vector2(244, 114 if not can_save else 124)
	gold_box.size = Vector2(72, 18)
	add_child(gold_box)
	var gold := Label.new()
	gold.text = "%d gold" % GameManager.gold
	gold.position = Vector2(8, 4)
	gold.size = Vector2(56, 10)
	gold.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	gold.add_theme_color_override("font_color", Color(0.91, 0.77, 0.35))
	gold_box.add_child(gold)


func _process(_delta: float) -> void:
	# The press that opened the menu is still "just pressed" this frame.
	if Engine.get_process_frames() == _opened_frame:
		return
	if UiInput.nav(&"down") or UiInput.nav(&"up"):
		Sfx.play("menu_move")
		var step := 1 if UiInput.nav(&"down") else -1
		_index = posmod(_index + step, _options.size())
		_cursor.target = _options[_index]
	elif Input.is_action_just_pressed("confirm"):
		Sfx.play("menu_confirm")
		match _options[_index].name:
			"Items": _open_field("items")
			"Magic": _open_field("magic")
			"Equip": _open_equip()
			"Formation": _open_formation()
			"Settings": _open_settings()
			"Status": _open_status()
			"Map": _open_map()
			"Quests": _open_quests()
			"Bestiary": _open_bestiary()
			"Save": _save()
			"Close": _close()
	elif Input.is_action_just_pressed("cancel") or Input.is_action_just_pressed("pause"):
		Sfx.play("menu_cancel")
		_close()


func _save() -> void:
	set_process(false)
	await SaveMenu.open(self, "save")
	set_process(true)
	_opened_frame = Engine.get_process_frames()  # don't re-read the closing press


func _open_map() -> void:
	set_process(false)
	await MapScreen.open(_player).closed
	set_process(true)
	_opened_frame = Engine.get_process_frames()  # don't re-read the closing press


## The bestiary (Milestone 34).
func _open_bestiary() -> void:
	set_process(false)
	await BestiaryScreen.open(self).closed
	set_process(true)
	_opened_frame = Engine.get_process_frames()  # don't re-read the closing press


func _open_status() -> void:
	set_process(false)
	await StatusScreen.open(self).closed
	set_process(true)
	_opened_frame = Engine.get_process_frames()  # don't re-read the closing press


## Items / Magic out of battle (Cory, 2026-12-06): FieldMenu, then the
## party summary is rebuilt so the new HP / MP show.
func _open_field(mode: String) -> void:
	set_process(false)
	await FieldMenu.open(self, mode).closed
	for child in _party_window.get_children():
		child.queue_free()
	for i in GameManager.party.size():
		_add_party_row(GameManager.party[i], 5.0 + i * ROW_H)
	set_process(true)
	_opened_frame = Engine.get_process_frames()  # don't re-read the closing press


## Formation and Settings (Milestone 32a / 32b). Formation changes rows, so
## the party summary is rebuilt after it.
func _open_formation() -> void:
	set_process(false)
	await FormationScreen.open(self).closed
	_rebuild_party()
	set_process(true)
	_opened_frame = Engine.get_process_frames()  # don't re-read the closing press


func _open_settings() -> void:
	set_process(false)
	await SettingsScreen.open(self).closed
	set_process(true)
	_opened_frame = Engine.get_process_frames()  # don't re-read the closing press


func _rebuild_party() -> void:
	for child in _party_window.get_children():
		child.queue_free()
	for i in GameManager.party.size():
		_add_party_row(GameManager.party[i], 5.0 + i * ROW_H)


func _open_quests() -> void:
	set_process(false)
	await QuestLog.open(self).closed
	set_process(true)
	_opened_frame = Engine.get_process_frames()  # don't re-read the closing press


func _close() -> void:
	get_tree().paused = false
	queue_free()


func _open_equip() -> void:
	# Ignore input for the fade-out: B here used to unpause the map mid-transition.
	set_process(false)
	GameManager.pending_spawn_position = _player.position
	GameManager.has_pending_spawn = true
	GameManager.reopen_pause_menu = true
	Transition.change_scene("res://scenes/equip/Equip.tscn")


## One member: their standing sprite, name / class / level on the first line,
## HP and MP (or Qi) numbers with bars under them.
func _add_party_row(member: Combatant, y: float) -> void:
	var sheet_path := "res://assets/sprites/%s_walk.png" % member.char_class.to_lower()
	if ResourceLoader.exists(sheet_path):
		var frame := AtlasTexture.new()
		frame.atlas = load(sheet_path)
		frame.region = Rect2(0, 0, 16, 32)  # idle, facing down
		var form := SetLooks.form_texture(member)
		var portrait := TextureRect.new()
		portrait.position = Vector2(8, y)
		if form != null:  # Act III form: a wider frame, centred on the same spot
			frame.atlas = form
			frame.region = Rect2(0, 0, SetLooks.FORM_W, 32)
			portrait.position.x -= (SetLooks.FORM_W - 16) / 2.0
		portrait.texture = frame
		portrait.material = SetLooks.material_for(member)  # armor set look (25b)
		if member.is_ko:
			portrait.modulate = Color(0.45, 0.4, 0.55)
		_party_window.add_child(portrait)

	_label(member.display_name, Vector2(30, y), 44)
	_label(CLASS_TITLES.get(member.char_class, ""), Vector2(74, y), 90).modulate = GREY
	_label("Lv %d" % member.level, Vector2(170, y), 54, HORIZONTAL_ALIGNMENT_RIGHT)

	_label("HP", Vector2(30, y + 11), 20).modulate = GREY
	_label("%d/%d" % [member.hp, member.max_hp], Vector2(50, y + 11), 70, HORIZONTAL_ALIGNMENT_RIGHT)
	_bar(Vector2(30, y + 22), 90, float(member.hp) / member.max_hp, HP_GREEN)

	if member.max_qi > 0:
		_label("Qi", Vector2(130, y + 11), 20).modulate = GREY
		var pips := QiPips.new()
		pips.max_qi = member.max_qi
		pips.qi = member.qi
		pips.position = Vector2(182, y + 13)
		_party_window.add_child(pips)
	elif member.max_mp > 0:
		_label("MP", Vector2(130, y + 11), 20).modulate = GREY
		_label("%d/%d" % [member.mp, member.max_mp], Vector2(150, y + 11), 74, HORIZONTAL_ALIGNMENT_RIGHT)
		_bar(Vector2(130, y + 22), 94, float(member.mp) / member.max_mp, MP_BLUE)


func _label(text: String, pos: Vector2, width: float, align := HORIZONTAL_ALIGNMENT_LEFT) -> Label:
	var label := Label.new()
	label.text = text
	label.position = pos
	label.size = Vector2(width, 10)
	label.horizontal_alignment = align
	_party_window.add_child(label)
	return label


func _bar(pos: Vector2, width: float, pct: float, color: Color) -> void:
	var track := ColorRect.new()
	track.position = pos
	track.size = Vector2(width, 3)
	track.color = BAR_TRACK
	_party_window.add_child(track)
	var fill := ColorRect.new()
	fill.position = pos
	fill.size = Vector2(width * clampf(pct, 0.0, 1.0), 3)
	fill.color = color
	_party_window.add_child(fill)
