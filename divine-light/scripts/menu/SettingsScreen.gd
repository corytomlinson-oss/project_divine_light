class_name SettingsScreen
extends CanvasLayer

# The Settings screen (Milestone 32b): pause menu and title screen. Up / Down
# picks a line, Left / Right changes it (saved at once), B closes. Debug
# builds also have "Send logs" (A): the balance logs go to the Handheld Store
# on the mini PC, if it answers. Away from home nothing is sent or lost.
#
#   await SettingsScreen.open(self).closed

signal closed

const GOLD := Color(0.91, 0.77, 0.35)
const GREY := Color(0.63, 0.61, 0.72)
const BAR_ON := Color(0.91, 0.77, 0.35)
const BAR_OFF := Color(0.22, 0.21, 0.30)
const ROWS := ["Music volume", "Sound volume", "Text speed", "Battle speed"]
const HELP := [
	"Left / right: louder or quieter. 0 turns the music off.",
	"Left / right: louder or quieter. 0 turns the sound effects off.",
	"How fast dialogue types out. A always shows the rest at once.",
	"How fast battles play: animations and messages. Auto (in the battle menu) repeats everyone's last action.",
]
const SEND_ROW := 4  # only in debug builds
const SEND_HELP := "A: send your play logs to the mini PC, for balancing. Only works on your home Wi-Fi; until then they're kept here."
const ROW_Y := 32.0
const ROW_H := 16.0

var store := StoreLogs.STORE  # tests point this at a stand-in
var _rows: Array = ROWS.duplicate()
var _sending := false
var _index := 0
var _was_paused := false
var _opened_frame := 0
var _labels: Array = []
var _values: Array = []      # Label for text values, Control holding bar segments for volumes
var _help := Label.new()
var _cursor := MenuCursor.new()


static func open(from: Node) -> SettingsScreen:
	var screen := SettingsScreen.new()
	from.get_tree().current_scene.add_child(screen)
	return screen


func _ready() -> void:
	layer = 20
	if OS.is_debug_build():
		_rows.append("Send logs")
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
	var title := _label(top, "Settings", Vector2(8, 4), 296)
	title.modulate = GOLD
	var body := Panel.new()
	body.position = Vector2(4, 26)
	body.size = Vector2(312, 90)
	add_child(body)
	for i in _rows.size():
		_labels.append(_label(self, "  " + _rows[i], Vector2(14, ROW_Y + i * ROW_H), 120))
		if i < 2:
			var bar := Control.new()
			bar.position = Vector2(150, ROW_Y + i * ROW_H + 3)
			add_child(bar)
			for k in 10:
				var seg := ColorRect.new()
				seg.position = Vector2(k * 9, 0)
				seg.size = Vector2(7, 5)
				bar.add_child(seg)
			_values.append(bar)
		else:
			_values.append(_label(self, "", Vector2(150, ROW_Y + i * ROW_H), 150))
	var help_box := Panel.new()
	help_box.position = Vector2(4, 120)
	help_box.size = Vector2(312, 38)
	add_child(help_box)
	_help.position = Vector2(8, 4)
	_help.size = Vector2(296, 30)
	_help.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	help_box.add_child(_help)
	var keys := _label(self, "Up / Down: choose    Left / Right: change    B: close", Vector2(8, 162), 304)
	keys.modulate = GREY
	add_child(_cursor)
	_refresh()


func _process(_delta: float) -> void:
	if Engine.get_process_frames() == _opened_frame or _sending:
		return
	if UiInput.nav(&"down") or UiInput.nav(&"up"):
		Sfx.play("menu_move")
		_index = posmod(_index + (1 if UiInput.nav(&"down") else -1), _rows.size())
		_refresh()
	elif _index != SEND_ROW and (UiInput.nav(&"left") or UiInput.nav(&"right")):
		_change(1 if UiInput.nav(&"right") else -1)
	elif _index == SEND_ROW and Input.is_action_just_pressed("confirm"):
		_send_logs()
	elif Input.is_action_just_pressed("cancel") or Input.is_action_just_pressed("pause"):
		Sfx.play("menu_cancel")
		get_tree().set_deferred("paused", _was_paused)
		closed.emit()
		queue_free()


func _change(step: int) -> void:
	match _index:
		0: Settings.music_volume = clampi(Settings.music_volume + step, 0, 10)
		1: Settings.sound_volume = clampi(Settings.sound_volume + step, 0, 10)
		2: Settings.text_speed = clampi(Settings.text_speed + step, 0, Settings.TEXT_SPEEDS.size() - 1)
		3: Settings.battle_speed = clampi(Settings.battle_speed + step, 1, 3)
	Settings.apply()
	Settings.save()
	Sfx.play("menu_move")  # on the sound bus, so it also previews the new level
	_refresh()


## Input waits until this is done: about 4 seconds at most if the store is away.
func _send_logs() -> void:
	_sending = true
	Sfx.play("menu_confirm")
	_values[SEND_ROW].text = "Sending..."
	var logs := StoreLogs.new()
	add_child(logs)
	_help.text = await logs.send("divine-light", BalanceLog.DIR, ["jsonl"], store)
	logs.queue_free()
	_values[SEND_ROW].text = ""
	_sending = false


func _refresh() -> void:
	for i in 2:
		var level: int = Settings.music_volume if i == 0 else Settings.sound_volume
		var bar: Control = _values[i]
		for k in 10:
			(bar.get_child(k) as ColorRect).color = BAR_ON if k < level else BAR_OFF
	_values[2].text = "<  %s  >" % Settings.TEXT_SPEEDS[Settings.text_speed]
	_values[3].text = "<  %dx  >" % Settings.battle_speed
	for i in _rows.size():
		_labels[i].modulate = Color.WHITE if i == _index else GREY
	_help.text = SEND_HELP if _index == SEND_ROW else HELP[_index]
	_cursor.target = _labels[_index]


func _label(parent: Node, text: String, pos: Vector2, width: float) -> Label:
	var label := Label.new()
	label.text = text
	label.position = pos
	label.size = Vector2(width, 10)
	parent.add_child(label)
	return label
