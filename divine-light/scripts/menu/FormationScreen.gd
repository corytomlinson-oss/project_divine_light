class_name FormationScreen
extends CanvasLayer

# The Formation screen (Milestone 32a; README "Outside battle: Formation can
# be swapped freely via the Formation menu"). Pause menu "Formation", or
# Select on the map. Each hero stands in their row - front row forward, back
# row behind - and A moves the highlighted hero to the other row, free. In
# battle a swap still costs that hero's turn (Swap Row).
#
#   await FormationScreen.open(self).closed

signal closed

const GOLD := Color(0.91, 0.77, 0.35)
const GREY := Color(0.63, 0.61, 0.72)
const ROW_H := 27.0
const TOP := 30.0
const FRONT_X := 150.0
const BACK_X := 230.0
## What the row changes for each class, beyond the general rule.
const CLASS_NOTES := {
	"Vael": "Divine Shield guards only the allies in Vael's row.",
	"Ryn": "Ki Blast hits at full power from either row.",
	"Lyra": "Tremor hits one foe from the front, every foe (weaker) from the back.",
	"Silas": "Shadow Strike needs the front row; Vanish moves him to the back.",
}
const RULE := "Back row: deals and takes 25% less melee damage. Magic is the same from both rows."

var _index := 0
var _was_paused := false
var _opened_frame := 0
var _names: Array = []
var _sprites: Array = []
var _row_labels: Array = []
var _help := Label.new()
var _cursor := MenuCursor.new()


static func open(from: Node) -> FormationScreen:
	var screen := FormationScreen.new()
	from.get_tree().current_scene.add_child(screen)
	return screen


func _ready() -> void:
	layer = 20
	process_mode = Node.PROCESS_MODE_ALWAYS
	_was_paused = get_tree().paused
	get_tree().paused = true
	_opened_frame = Engine.get_process_frames()
	var bg := ColorRect.new()
	bg.color = Color(0.04, 0.04, 0.12)
	bg.size = Vector2(320, 180)
	add_child(bg)
	var top := Panel.new()
	top.position = Vector2(4, 4)
	top.size = Vector2(312, 18)
	add_child(top)
	_label(top, "Formation", Vector2(8, 4), 120).modulate = GOLD
	var keys := _label(top, "A: swap row    B: close", Vector2(150, 4), 154)
	keys.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	keys.modulate = GREY
	var body := Panel.new()
	body.position = Vector2(4, 26)
	body.size = Vector2(312, 150)
	add_child(body)
	for i in GameManager.party.size():
		var m: Combatant = GameManager.party[i]
		var y := TOP + i * ROW_H
		_names.append(_label(self, "  " + m.display_name, Vector2(14, y + 8), 80))
		_row_labels.append(_label(self, "", Vector2(80, y + 8), 60))
		_sprites.append(_portrait(m))
	_help.position = Vector2(14, 0)
	_help.size = Vector2(292, 30)
	_help.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_help.modulate = GREY
	add_child(_help)
	add_child(_cursor)
	_refresh()


## The hero's standing sprite (idle, facing down), with their armor-set look.
func _portrait(m: Combatant) -> TextureRect:
	var portrait := TextureRect.new()
	var sheet := "res://assets/sprites/%s_walk.png" % m.char_class.to_lower()
	var frame := AtlasTexture.new()
	if ResourceLoader.exists(sheet):
		frame.atlas = load(sheet)
		frame.region = Rect2(0, 0, 16, 32)
	var form := SetLooks.form_texture(m)
	if form != null:
		frame.atlas = form
		frame.region = Rect2(0, 0, SetLooks.FORM_W, 32)
	portrait.texture = frame
	portrait.material = SetLooks.material_for(m)
	if m.is_ko:
		portrait.modulate = Color(0.45, 0.4, 0.55)
	add_child(portrait)
	return portrait


func _process(_delta: float) -> void:
	if Engine.get_process_frames() == _opened_frame:
		return
	var n := GameManager.party.size()
	if n > 0 and (UiInput.nav(&"down") or UiInput.nav(&"up")):
		Sfx.play("menu_move")
		_index = posmod(_index + (1 if UiInput.nav(&"down") else -1), n)
		_refresh()
	elif n > 0 and (Input.is_action_just_pressed("confirm") or UiInput.nav(&"left") or UiInput.nav(&"right")):
		var m: Combatant = GameManager.party[_index]
		m.row = "back" if m.row == "front" else "front"
		Sfx.play("menu_confirm")
		_refresh()
	elif Input.is_action_just_pressed("cancel") or Input.is_action_just_pressed("pause") \
			or Input.is_action_just_pressed("formation"):
		Sfx.play("menu_cancel")
		get_tree().set_deferred("paused", _was_paused)
		closed.emit()
		queue_free()


func _refresh() -> void:
	for i in GameManager.party.size():
		var m: Combatant = GameManager.party[i]
		var y := TOP + i * ROW_H
		var w: float = _sprites[i].texture.get_width() if _sprites[i].texture != null else 16.0
		_sprites[i].position = Vector2((FRONT_X if m.row == "front" else BACK_X) - w / 2.0 + 8.0, y - 3)
		_row_labels[i].text = "Front" if m.row == "front" else "Back"
		_row_labels[i].modulate = Color.WHITE if m.row == "front" else GREY
		_names[i].modulate = Color.WHITE if i == _index else GREY
	if GameManager.party.is_empty():
		return
	var hero: Combatant = GameManager.party[_index]
	_help.position.y = TOP + GameManager.party.size() * ROW_H + 4
	_help.text = RULE + " " + CLASS_NOTES.get(hero.char_class, "")
	_cursor.target = _names[_index]


func _label(parent: Node, text: String, pos: Vector2, width: float) -> Label:
	var label := Label.new()
	label.text = text
	label.position = pos
	label.size = Vector2(width, 10)
	parent.add_child(label)
	return label
