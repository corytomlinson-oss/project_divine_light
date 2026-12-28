extends Node2D

# The title screen (Milestone 19b) - the game's main scene now. New Game plays
# the intro movie, then the class select (20a). Continue opens the load
# screen (22a: the 3 slots and the autosave); it's greyed out when there's no
# save at all. Resume (22b) appears on top when the game was suspended - it
# picks up exactly where you left off, then the suspend is gone.

const CLASS_SELECT := "res://scenes/title/ClassSelect.tscn"
const INTRO := "res://data/cutscenes/intro.scene"

var _index := 0
var _busy := false
var _can_continue := false
var _cursor := MenuCursor.new()

@onready var _options: Array = $Menu/Options.get_children()


func _ready() -> void:
	add_child(_cursor)
	Music.play("intro")
	GameManager.in_game = false  # the play-time clock stops on the title
	if GameManager.has_suspend():
		var resume := Label.new()
		resume.name = "Resume"
		resume.text = "  Resume"
		$Menu/Options.add_child(resume)
		$Menu/Options.move_child(resume, 0)
		$Menu.offset_top -= 10
		_options = $Menu/Options.get_children()
	# Settings (32b) and Exit (Cory, 2026-12-28) under Continue.
	for option: String in ["Settings", "Exit"]:
		var label := Label.new()
		label.name = option
		label.text = "  " + option
		$Menu/Options.add_child(label)
		$Menu.offset_bottom += 10
		$Menu/Options.offset_bottom += 10
	_options = $Menu/Options.get_children()
	_can_continue = GameManager.any_save_exists()
	if not _can_continue:
		$Menu/Options/Continue.modulate = Color(0.5, 0.5, 0.58)
	_cursor.target = _options[_index]


func _process(_delta: float) -> void:
	if _busy or Transition.is_busy():
		return
	if UiInput.nav(&"down") or UiInput.nav(&"up"):
		Sfx.play("menu_move")
		_index = posmod(_index + (1 if UiInput.nav(&"down") else -1), _options.size())
		_cursor.target = _options[_index]
	elif Input.is_action_just_pressed("confirm"):
		match _options[_index].name:
			"Resume": _resume()
			"NewGame": _new_game()
			"Settings": _settings()
			"Exit": _exit()
			"Continue":
				if _can_continue:
					_continue()
				else:
					Sfx.play("menu_cancel")


func _new_game() -> void:
	_busy = true
	Sfx.play("menu_confirm")
	Music.stop(0.8)
	await Transition.fade_out(0.8)
	_cursor.target = null
	await Cutscene.play(INTRO)
	Transition.change_scene(CLASS_SELECT)


func _settings() -> void:
	_busy = true
	Sfx.play("menu_confirm")
	await SettingsScreen.open(self).closed
	await get_tree().process_frame  # don't re-read the closing press
	_busy = false


## Closes the game. A suspended game stays suspended: only Resume uses it up.
func _exit() -> void:
	_busy = true
	Sfx.play("menu_confirm")
	Music.stop(0.4)
	await Transition.fade_out(0.4)
	get_tree().quit()


func _resume() -> void:
	_busy = true
	Sfx.play("menu_confirm")
	Music.stop(0.6)
	var where := GameManager.resume()
	if where == "":
		get_tree().reload_current_scene()
		return
	Transition.change_scene(where)


func _continue() -> void:
	_busy = true
	Sfx.play("menu_confirm")
	var slot := await SaveMenu.open(self, "load")
	if slot < 0 or not GameManager.load_game(slot):
		_busy = false
		return
	Music.stop(0.6)
	# The save remembers the map and the spot on it (22a).
	Transition.change_scene(GameManager.current_scene_path)
