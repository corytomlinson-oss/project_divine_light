extends CharacterBody2D

const TILE_SIZE: int = 16
const MOVE_SPEED: float = 96.0
const WALL_ATLAS_COORDS := Vector2i(1, 0)
const DOOR_ATLAS_COORDS := Vector2i(2, 0)
const BOSS_ATLAS_COORDS := Vector2i(4, 0)
const CAPTIVE_ATLAS_COORDS := Vector2i(3, 0)

var _moving: bool = false
var _sliding: bool = false  # on ice (25b): carried along, no input, until it ends
var _target: Vector2
var _steps_to_encounter: float = 0.0
## "down" / "up" / "left" / "right". Left has no art of its own - it plays the
## "side" animations (drawn facing right) with flip_h.
var _facing: String = "down"
## True while an A-press interaction (talking, the inn, a shop, a chest) is
## still running. The inn fades and waits between its prompts with no scene
## playing, and a second A at the inn door there started a second stay and a
## second save menu on top of the first, which left the tree paused (Cory's
## playthrough bug #4). Lives on the Player, so a scene change clears it.
var _interacting: bool = false
@onready var _tile_map: TileMapLayer = get_parent()
@onready var _sprite: AnimatedSprite2D = $AnimatedSprite2D


func _ready() -> void:
	add_to_group("player")  # how cutscenes find the player (Milestone 19a)
	_target = position
	# On the map you see the party's leader - whoever you started as
	# (Milestone 20a; Player.tscn's default is Vael's walk sheet).
	if not GameManager.party.is_empty():
		var path := "res://assets/sprites/%s_frames.tres" % GameManager.party[0].char_class.to_lower()
		if ResourceLoader.exists(path):
			_sprite.sprite_frames = load(path)
		_sprite.material = SetLooks.material_for(GameManager.party[0])  # armor set look (25b)
		_sprite.sprite_frames = SetLooks.frames_for(GameManager.party[0], _sprite.sprite_frames)  # Act III form
	# Deferred: the map's _ready runs after this one, and a dungeon only knows
	# its kingdom and whether it's cleared by then (rolled early, every dungeon
	# got Act I's spacing).
	_reset_encounter_counter.call_deferred()
	# Deferred: by then the map has put the player in place (Milestone 22a).
	GameManager.autosave_if_pending.call_deferred()
	if GameManager.reopen_pause_menu:
		GameManager.reopen_pause_menu = false
		_reopen_pause_menu()


func _process(delta: float) -> void:
	if _moving:
		var step: float = MOVE_SPEED * (1.6 if _sliding else _wade_factor() * _run_factor()) * delta
		var left_to_go: float = position.distance_to(_target)
		if step < left_to_go:
			position = position.move_toward(_target, step)
			return
		position = _target
		_moving = false
		_on_tile_entered()
		# Sliding ice (25b): keep going the same way until something stops you
		# or the ice ends; no steering on the way.
		var slide := _slide_direction()
		_sliding = slide != Vector2.ZERO
		if _sliding:
			_target = position + slide * TILE_SIZE
			_moving = true
			position = position.move_toward(_target, step - left_to_go)
			return
		# Still holding a direction: start the next tile this same frame and
		# spend the leftover distance on it. Waiting a frame stalled the walk
		# for one frame on every tile, which read as stutter.
		if not (Transition.is_busy() or Cutscene.is_playing() or get_tree().paused):
			_handle_input()
			if _moving:
				position = position.move_toward(_target, step - left_to_go)
	elif Cutscene.is_playing() or _interacting or Transition.is_busy():
		# Transition.is_busy(): the tree runs again during the fade-in, and B or
		# Start there opened a second pause menu next to the one coming back from
		# Equip.
		pass  # a cutscene or an interaction is running; no input until it ends
	elif Input.is_action_just_pressed("pause"):
		# Start opens the pause menu (Milestone 17c; only Start since 32c, when
		# B became run). Lives here, not in Overworld.gd/Dungeon.gd, since
		# Player.gd is shared by every map.
		_open_pause_menu()
	elif Input.is_action_just_pressed("formation"):
		_play_anim("idle")
		Sfx.play("menu_confirm")
		FormationScreen.open(self)  # Select (32a)
	elif Input.is_action_just_pressed("map"):
		_play_anim("idle")
		Sfx.play("menu_confirm")
		MapScreen.open(self)
	elif Input.is_action_just_pressed("confirm"):
		_interact()
	else:
		_handle_input()


## A talks to whatever is on the tile you're facing (Milestone 20a): the map
## decides what that means (a villager, the innkeeper, Frank's stall).
func _interact() -> void:
	var dirs := {"up": Vector2i.UP, "down": Vector2i.DOWN, "left": Vector2i.LEFT, "right": Vector2i.RIGHT}
	var front: Vector2i = _tile_map.local_to_map(position) + dirs[_facing]
	var map_root: Node = _tile_map.get_parent()
	if map_root.has_method("interact"):
		_play_anim("idle")
		_interacting = true
		await map_root.interact(front, _facing)
		_interacting = false


## Back from a screen the pause menu opened (Equip): show the menu again once
## the fade-in is done - the transition unpauses the tree when it finishes,
## which would otherwise leave the menu open over a running map.
func _reopen_pause_menu() -> void:
	if Transition.is_busy():
		await Transition.finished
	else:
		await get_tree().process_frame  # let the map controller place the player
	PauseMenu.open(self)


func _open_pause_menu() -> void:
	_play_anim("idle")
	Sfx.play("menu_confirm")
	PauseMenu.open(self)


func _handle_input() -> void:
	var dir := Vector2.ZERO

	if Input.is_action_pressed("right"):
		dir = Vector2.RIGHT
	elif Input.is_action_pressed("left"):
		dir = Vector2.LEFT
	elif Input.is_action_pressed("down"):
		dir = Vector2.DOWN
	elif Input.is_action_pressed("up"):
		dir = Vector2.UP

	if dir == Vector2.ZERO:
		_sprite.speed_scale = 1.0  # stopped running
		_play_anim("idle")
		return

	_face(dir)
	var next_target: Vector2 = position + dir * TILE_SIZE
	if not _is_walkable(next_target):
		# Turn to face the wall but stay standing, like classic tile RPGs.
		_play_anim("idle")
		return

	_target = next_target
	_moving = true
	_play_anim("walk")


## Holding B runs (Milestone 32c, Cory: hold B to run, Start for the menu):
## twice the speed, and the walk cycle plays twice as fast. Wading still
## slows you; ice ignores it (sliding has its own speed).
func _run_factor() -> float:
	var running := Input.is_action_pressed("cancel")
	_sprite.speed_scale = 2.0 if running else 1.0
	return 2.0 if running else 1.0


## Flood water (25d) slows you to a wade.
func _wade_factor() -> float:
	var map_root: Node = _tile_map.get_parent()
	if map_root.has_method("is_wading") and map_root.is_wading(_tile_map.local_to_map(position)):
		return 0.6
	return 1.0


## Standing on ice (the map says which tiles are slippery) with open floor
## ahead in the direction you're facing: that's where you slide.
func _slide_direction() -> Vector2:
	if Transition.is_busy() or Cutscene.is_playing() or get_tree().paused:
		return Vector2.ZERO
	var map_root: Node = _tile_map.get_parent()
	if not (map_root.has_method("is_slippery") and map_root.is_slippery(_tile_map.local_to_map(position))):
		return Vector2.ZERO
	var dirs := {"up": Vector2.UP, "down": Vector2.DOWN, "left": Vector2.LEFT, "right": Vector2.RIGHT}
	var dir: Vector2 = dirs[_facing]
	if not _is_walkable(position + dir * TILE_SIZE):
		return Vector2.ZERO
	_play_anim("idle")  # a still pose while gliding
	return dir


func _face(dir: Vector2) -> void:
	if dir == Vector2.RIGHT:
		_facing = "right"
	elif dir == Vector2.LEFT:
		_facing = "left"
	elif dir == Vector2.DOWN:
		_facing = "down"
	else:
		_facing = "up"


## Only called from _handle_input(), never on tile arrival - holding a
## direction goes arrive -> _handle_input() -> walk again on the next frame,
## and play() with the already-playing animation continues it rather than
## restarting, so the walk cycle runs smoothly across tiles instead of
## flashing the idle frame at every tile boundary.
func _play_anim(kind: String) -> void:
	var sheet_dir: String = "side" if _facing == "left" or _facing == "right" else _facing
	_sprite.flip_h = _facing == "left"
	_sprite.play(kind + "_" + sheet_dir)


func _is_walkable(world_pos: Vector2) -> bool:
	var cell: Vector2i = _tile_map.local_to_map(world_pos)
	var map_root: Node = _tile_map.get_parent()
	# Secret paths through the overworld's trees (23c).
	if map_root.has_method("is_secret_path") and map_root.is_secret_path(cell):
		return true
	if _tile_map.get_cell_atlas_coords(cell) == WALL_ATLAS_COORDS:
		return false
	# Maps can block more: water, buildings, people standing there (20a).
	return not (map_root.has_method("is_blocked") and map_root.is_blocked(cell))


func _on_tile_entered() -> void:
	var cell: Vector2i = _tile_map.local_to_map(position)
	var coords: Vector2i = _tile_map.get_cell_atlas_coords(cell)
	var map_root: Node = _tile_map.get_parent()
	if map_root.has_method("on_player_moved"):
		map_root.on_player_moved(cell)  # the dungeon auto-map
	# The gate tile is always a door; maps can declare others (the overworld's
	# stone arches into dungeons).
	if coords == DOOR_ATLAS_COORDS or (map_root.has_method("is_door") and map_root.is_door(cell)):
		_use_door(cell)
		return
	if coords == BOSS_ATLAS_COORDS:
		_trigger_boss_battle()
		return
	if coords == CAPTIVE_ATLAS_COORDS and map_root.has_method("on_captive_tile"):
		# A captive's rune (Milestone 20a): the dungeon decides what happens.
		map_root.on_captive_tile(cell)
		return
	_check_encounter()


func _use_door(cell: Vector2i) -> void:
	var map_root: Node = _tile_map.get_parent()
	if not map_root.has_method("get_door_destination"):
		return
	var dest: Dictionary = map_root.get_door_destination(cell)
	if dest.get("boss", false):
		# A door guarded by a boss (an escape warden): walking up to it starts
		# the fight.
		_trigger_boss_battle()
	elif dest.has("blocked"):
		# A gated or unfinished door (Milestone 20a): say why, stay put.
		Cutscene.play_text("narrate " + String(dest["blocked"]))
	elif not dest.is_empty():
		# A line on the way through (a quest key opening a dungeon, 24).
		if dest.has("say"):
			await Cutscene.play_text(String(dest["say"]))
		Transition.change_scene(dest["scene"])


func _check_encounter() -> void:
	# Towns are safe zones: no random fights. Maps can be safe too (a dungeon
	# with its boss beaten and every chest open).
	var map_root: Node = _tile_map.get_parent()
	if map_root is Town or (map_root.has_method("is_safe") and map_root.is_safe()):
		return
	# A guard, hunt target or boss this step already started its own scene.
	if Cutscene.is_playing() or Transition.is_busy():
		return
	# A running step counts half (2026-12-15): running covers ground twice as
	# fast, and counting it whole made fights come twice as often per second.
	_steps_to_encounter -= 0.5 if (Input.is_action_pressed("cancel") and not _sliding) else 1.0
	if _steps_to_encounter <= 0.0:
		_reset_encounter_counter()
		# Caught wading in flood water (25d): the enemies are quicker.
		GameManager.battle_in_water = map_root.has_method("is_wading") and map_root.is_wading(_tile_map.local_to_map(position))
		GameManager.pending_spawn_position = position
		GameManager.has_pending_spawn = true
		Transition.to_battle()


## Fixed, visible encounter (Milestone 14) - unlike _check_encounter()'s random
## step-triggered roll, walking onto a boss tile always starts a fight.
func _trigger_boss_battle() -> void:
	GameManager.pending_spawn_position = position
	GameManager.has_pending_spawn = true
	GameManager.pending_boss_battle = true
	Transition.to_battle()


## For map scripts that start the boss fight themselves (a captive's jailer).
func start_boss_battle() -> void:
	_trigger_boss_battle()


## A fight against these exact enemies (stat dicts, like EnemyData's), started
## by the map - a mimic (23b). Fleeing is allowed; it isn't a boss.
func start_battle_against(enemies: Array) -> void:
	_play_anim("idle")
	GameManager.pending_spawn_position = position
	GameManager.has_pending_spawn = true
	GameManager.debug_encounter = enemies
	Transition.to_battle()


func _reset_encounter_counter() -> void:
	# Maps can space fights out more (the big overworld, 23c).
	var map_root: Node = _tile_map.get_parent() if _tile_map != null else null
	var steps := Vector2i(10, 20)
	if map_root != null and map_root.has_method("encounter_steps"):
		steps = map_root.encounter_steps()
	# An area the party has outleveled is quieter: twice the steps (2026-12-15).
	var mult := 2 if EnemyData.outleveled(GameManager.current_location, GameManager.party) else 1
	_steps_to_encounter = randi_range(steps.x, steps.y) * mult


## Directly repositions the player, bypassing the tile-to-tile tween. For a
## map's own controller script to call right after generating/loading its
## layout (Dungeon.gd uses this for the procedurally-chosen spawn point) -
## distinct from GameManager's pending-spawn mechanism, which is specifically
## for "restore where I was before a battle interrupted me."
func snap_to(world_pos: Vector2) -> void:
	position = world_pos
	_target = world_pos
	_moving = false
