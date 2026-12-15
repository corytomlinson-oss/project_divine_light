class_name BestiaryScreen
extends CanvasLayer

# The bestiary (Milestone 34): Bestiary in the pause menu. Left, every enemy in
# the order the game meets them ("???" until fought); right, the highlighted
# one: its battle sprite (idle frame, native size), number, HP, how many have
# fallen, where it lives, its weaknesses and what it does in plain words
# (Bestiary.gd). Up / Down move through the list, L1 / R1 jump a page,
# Left / Right scroll a long entry, B closes. Code-built like the quest log.

signal closed

const GOLD := Color(0.91, 0.77, 0.35)
const GREY := Color(0.63, 0.61, 0.72)
const DIM := Color(0.42, 0.40, 0.50)
const RED := Color(1.0, 0.55, 0.5)
const BLUE := Color(0.6, 0.8, 1.0)
const ROWS := 15          # list rows on screen
const ROW_H := 10.0
const LIST_TOP := 20.0
const TEXT_W := 172.0     # the detail text column
const TEXT_TOP := 88.0
const TEXT_H := 80.0      # whole 10px lines, so scrolling never cuts one in half

var _index := 0
var _top := 0             # first list row on screen
var _was_paused := false
var _opened_frame := 0
var _rows: Array = []     # list labels, one per visible row
var _cursor := MenuCursor.new()
var _list_hint := ScrollHint.new()
var _text_hint := ScrollHint.new()
var _count: Label
# the detail side
var _sprite := TextureRect.new()
var _name: Label
var _facts: Label
var _text: VBoxContainer
var _scroll := 0.0


static func open(from: Node) -> BestiaryScreen:
	var screen := BestiaryScreen.new()
	from.get_tree().current_scene.add_child(screen)
	return screen


func _ready() -> void:
	layer = 20  # with the map and the quest log: above the pause menu
	process_mode = Node.PROCESS_MODE_ALWAYS
	_was_paused = get_tree().paused
	get_tree().paused = true
	_opened_frame = Engine.get_process_frames()
	var bg := ColorRect.new()
	bg.color = Color(0.04, 0.04, 0.12)
	bg.size = Vector2(320, 180)
	add_child(bg)

	# the list
	var list_window := _panel(Vector2(4, 4), Vector2(120, 172))
	var title := _label("Bestiary", GOLD, Vector2(8, 4), 60)
	list_window.add_child(title)
	_count = _label("", GREY, Vector2(60, 4), 52)
	_count.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	list_window.add_child(_count)
	for i in ROWS:
		var row := _label("", Color.WHITE, Vector2(4, LIST_TOP - 4 + i * ROW_H), 110)
		row.clip_text = true
		list_window.add_child(row)
		_rows.append(row)
	_list_hint.position = Vector2(113, LIST_TOP - 2)
	_list_hint.height = ROWS * ROW_H - 5
	list_window.add_child(_list_hint)

	# the entry
	var detail := _panel(Vector2(128, 4), Vector2(188, 172))
	var frame := ColorRect.new()  # the snapshot's backdrop
	frame.color = Color(0.11, 0.10, 0.18)
	frame.position = Vector2(6, 6)
	frame.size = Vector2(68, 68)
	detail.add_child(frame)
	_sprite.position = Vector2(8, 8)
	_sprite.size = Vector2(64, 64)
	_sprite.stretch_mode = TextureRect.STRETCH_KEEP  # native size, never scaled
	detail.add_child(_sprite)
	_name = _label("", GOLD, Vector2(80, 6), 102)
	_name.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	detail.add_child(_name)
	_facts = _label("", Color.WHITE, Vector2(80, 28), 102)
	detail.add_child(_facts)
	var clip := Control.new()
	clip.position = Vector2(8, TEXT_TOP - 4)
	clip.size = Vector2(TEXT_W, TEXT_H)
	clip.clip_contents = true
	detail.add_child(clip)
	_text = VBoxContainer.new()
	_text.size = Vector2(TEXT_W, TEXT_H)
	_text.add_theme_constant_override("separation", 0)
	clip.add_child(_text)
	_text_hint.position = Vector2(181, TEXT_TOP - 4)
	_text_hint.height = TEXT_H - 4
	detail.add_child(_text_hint)

	add_child(_cursor)
	_count.text = "%d/%d" % [Bestiary.seen_count(), Bestiary.ENTRIES.size()]
	_refresh()


func _panel(at: Vector2, size: Vector2) -> Panel:
	var p := Panel.new()
	p.position = at
	p.size = size
	add_child(p)
	return p


func _label(text: String, color: Color, at := Vector2.ZERO, width := 0.0) -> Label:
	var label := Label.new()
	label.text = text
	label.position = at
	if width > 0.0:
		label.size = Vector2(width, 10)
	label.add_theme_color_override("font_color", color)
	return label


func _wrapped(text: String, color: Color) -> Label:
	var label := Label.new()
	label.text = text
	label.add_theme_color_override("font_color", color)
	label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	label.custom_minimum_size.x = TEXT_W
	return label


# ---------------------------------------------------------------- drawing

func _refresh() -> void:
	var total := Bestiary.ENTRIES.size()
	_top = clampi(_top, maxi(0, _index - ROWS + 1), mini(_index, maxi(0, total - ROWS)))
	for i in ROWS:
		var at := _top + i
		var row: Label = _rows[i]
		if at >= total:
			row.text = ""
			continue
		var enemy_name: String = Bestiary.ENTRIES[at]
		if Bestiary.is_seen(enemy_name):
			row.text = "  " + Bestiary.list_name(enemy_name)
			row.add_theme_color_override("font_color", Color.WHITE)
		else:
			row.text = "  ???"
			row.add_theme_color_override("font_color", DIM)
	_cursor.target = _rows[_index - _top]
	_list_hint.more_above = _top > 0
	_list_hint.more_below = _top + ROWS < total
	_show_entry(Bestiary.ENTRIES[_index])


func _show_entry(enemy_name: String) -> void:
	for child in _text.get_children():
		child.queue_free()
	_scroll = 0.0
	_text.position.y = 0.0
	var number := "No. %02d" % Bestiary.number(enemy_name)
	if not Bestiary.is_seen(enemy_name):
		_sprite.texture = null
		_name.text = "???"
		_facts.text = number
		_text.add_child(_wrapped("Not met yet.", GREY))
		return
	var entry: Dictionary = GameManager.bestiary[enemy_name]
	var tex := Bestiary.snapshot(enemy_name)
	_sprite.texture = tex
	if tex != null:  # stand on the frame's floor, centred
		var size := tex.get_size()
		_sprite.size = size
		_sprite.position = Vector2(8 + (64 - size.x) / 2.0, 8 + 64 - size.y)
	_name.text = enemy_name
	var facts := [number, "HP %d" % int(entry.get("hp", 0))]
	if int(entry.get("defeated", 0)) > 0:
		facts.append("Defeated: %d" % int(entry["defeated"]))
	_facts.position.y = 6 + _name.get_line_count() * 10 + 2
	_facts.text = "\n".join(facts)
	_text.add_child(_wrapped(Bestiary.where(enemy_name), GREY))
	var d := Bestiary.defenses(enemy_name)
	if not d["weak"].is_empty():
		_text.add_child(_wrapped("Weak: " + ", ".join(d["weak"]), RED))
	if not d["immune"].is_empty():
		_text.add_child(_wrapped("Immune: " + ", ".join(d["immune"]), BLUE))
	for note: String in d["notes"]:
		_text.add_child(_wrapped(note, BLUE))
	for line: String in Bestiary.abilities(enemy_name):
		_text.add_child(_wrapped(line, Color.WHITE))


func _max_scroll() -> float:
	return maxf(0.0, _text.get_combined_minimum_size().y - TEXT_H)


# ---------------------------------------------------------------- input

func _process(_delta: float) -> void:
	_text_hint.more_above = _scroll > 0.0
	_text_hint.more_below = _scroll < _max_scroll()
	# The press that opened the screen is still "just pressed" this frame.
	if Engine.get_process_frames() == _opened_frame:
		return
	var total := Bestiary.ENTRIES.size()
	var moved := -1
	if UiInput.nav(&"down"):
		moved = posmod(_index + 1, total)
	elif UiInput.nav(&"up"):
		moved = posmod(_index - 1, total)
	elif UiInput.nav(&"next_member"):
		moved = mini(_index + ROWS, total - 1)
	elif UiInput.nav(&"prev_member"):
		moved = maxi(_index - ROWS, 0)
	if moved >= 0 and moved != _index:
		Sfx.play("menu_move")
		_index = moved
		_refresh()
		return
	var step := 0.0
	if UiInput.nav(&"right"):
		step = ROW_H
	elif UiInput.nav(&"left"):
		step = -ROW_H
	if step != 0.0:
		_scroll = clampf(_scroll + step, 0.0, _max_scroll())
		_text.position.y = -_scroll
	if Input.is_action_just_pressed("cancel") or Input.is_action_just_pressed("pause"):
		Sfx.play("menu_cancel")
		# Deferred, like the quest log: un-pausing now would let the pause menu
		# read this same press.
		get_tree().set_deferred("paused", _was_paused)
		closed.emit()
		queue_free()
