extends Node

# Player settings (Milestone 32b), autoloaded as "Settings". One file for the
# whole game, not per save: user://settings.cfg. Changed on the Settings screen
# (SettingsScreen.gd: the pause menu and the title), saved at once, applied at
# startup.
#
#   music_volume / sound_volume  0-10 (10 = as mixed; 0 = silent)
#   text_speed                   0 slow, 1 normal, 2 fast, 3 instant (cutscenes)
#   battle_speed                 1, 2 or 3 (Battle sets Engine.time_scale)

const PATH := "user://settings.cfg"
const TEXT_SPEEDS := ["Slow", "Normal", "Fast", "Instant"]
const TEXT_CPS := [25.0, 45.0, 90.0, 0.0]  # characters per second; 0 = all at once
const MUSIC_BUS := "Music"
const SOUND_BUS := "Sound"

var music_volume := 8
var sound_volume := 8
var text_speed := 1
var battle_speed := 1


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	for bus: String in [MUSIC_BUS, SOUND_BUS]:
		if AudioServer.get_bus_index(bus) == -1:
			AudioServer.add_bus()
			AudioServer.set_bus_name(AudioServer.bus_count - 1, bus)
	var cfg := ConfigFile.new()
	if cfg.load(PATH) == OK:
		music_volume = clampi(int(cfg.get_value("audio", "music", music_volume)), 0, 10)
		sound_volume = clampi(int(cfg.get_value("audio", "sound", sound_volume)), 0, 10)
		text_speed = clampi(int(cfg.get_value("game", "text_speed", text_speed)), 0, 3)
		battle_speed = clampi(int(cfg.get_value("game", "battle_speed", battle_speed)), 1, 3)
	apply()


func apply() -> void:
	_set_bus(MUSIC_BUS, music_volume)
	_set_bus(SOUND_BUS, sound_volume)


func save() -> void:
	var cfg := ConfigFile.new()
	cfg.set_value("audio", "music", music_volume)
	cfg.set_value("audio", "sound", sound_volume)
	cfg.set_value("game", "text_speed", text_speed)
	cfg.set_value("game", "battle_speed", battle_speed)
	cfg.save(PATH)


## Characters per second for the dialogue box; 0 means show it all at once.
func text_cps() -> float:
	return TEXT_CPS[text_speed]


## 10 steps; 8 is the old fixed mix (0 dB), 10 a little louder, 0 silent.
func _set_bus(bus: String, level: int) -> void:
	var i := AudioServer.get_bus_index(bus)
	AudioServer.set_bus_mute(i, level == 0)
	AudioServer.set_bus_volume_db(i, 0.0 if level == 0 else linear_to_db(level / 8.0))
