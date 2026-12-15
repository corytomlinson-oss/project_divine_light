class_name VorathFall
extends ActOneFinale

# The fall of Vorath (Cory, 2026-11-10: "an awesome action scene that shows
# the defeat of Vorath... 16 bit... the final strikes should actually pop").
# Plays the moment the last battle is won, before the farewell scene. On the
# finale's machinery, but its actors are the movie's own 16-bit sheets
# (assets/movie/*_hd.png, built by assets/movie/source/): one row of poses
# each, shown by frame, moved by tweens.
#
#   light     the four as they are; the light answers and they stand in
#             their final forms
#   looming   Vorath gathers the Unraveling
#   Vael      his shield takes the void, then the greatsword comes down
#   Ryn       a flurry, a rising blow, a ki blast from both palms
#   Lyra      fire, ice, lightning, then all of it down the staff
#   Silas     out of the dark, from three sides, then from above
#   Frank     the Final Unraveling comes anyway; Frank drops the merchant
#             and holds it behind a wall of light
#   the end   all four strike, one after another; Vorath breaks apart
#
# Start or F3 skips. F10 previews it on any map (Cutscene.gd).

# Shot starts, on the bar lines of the movie's own track ("vorath_fall" in
# build_music.py: 160 BPM, 1.5s a bar); the freeze frame lands near bar 25
# (37.5s), where the track is cut.
const T_LOOM := 3.0
const T_VAEL := 7.5
const T_RYN := 12.0
const T_LYRA := 16.5
const T_SILAS := 21.0
const T_FRANK := 25.5
const T_FINAL := 33.0
const T_OVER := 44.0

const FLOOR := 154.0
const CHEST := Vector2(80, 74)     # where blows land on Vorath
const HANDS := Vector2(148, 64)    # where his casts leave from
const VIOLET := Color(0.59, 0.24, 0.9)
const LILAC := Color(0.9, 0.67, 1.0)
const SHEETS := {
	"vael": ["ready", "windup", "leap", "slash", "impact", "hold", "guard", "dash"],
	"ryn": ["ready", "dash", "jab", "cross", "kick", "upper", "palm", "hold"],
	"lyra": ["ready", "glide", "raise", "thrust", "channel", "unleash", "hold", "brace"],
	"silas": ["ready", "dash", "leap", "slash_a", "slash_b", "plunge", "impact", "hold"],
	"vorath": ["loom_a", "loom_b", "charge", "unleash", "stagger", "cracked", "shatter"],
	"frank": ["descend", "spread", "ward", "strain", "bless"],
}
const HOME := {"vael": 180.0, "ryn": 216.0, "lyra": 252.0, "silas": 288.0}
const BEHIND := {"vael": 214.0, "ryn": 244.0, "lyra": 274.0, "silas": 302.0}  # bunched up behind Frank

var _v: Sprite2D      # Vorath, rebuilt with each shot
var _bg: TextureRect
var _loom: Tween


## A ball of the Unraveling: dark, rimmed in violet, arcs turning inside it.
class Orb extends Node2D:
	var r := 2.0
	var spin := 0.0

	func _process(delta: float) -> void:
		spin += delta * 9.0
		queue_redraw()

	func _draw() -> void:
		draw_circle(Vector2.ZERO, r + 4.0, Color(0.59, 0.24, 0.9, 0.5))
		draw_circle(Vector2.ZERO, r + 2.0, Color(0.9, 0.67, 1.0))
		draw_circle(Vector2.ZERO, r, Color(0.03, 0.0, 0.07))
		for k in 3:
			draw_arc(Vector2.ZERO, r * (0.3 + k * 0.25), spin + k * 2.1, spin + k * 2.1 + 2.2, 10, Color(0.59, 0.24, 0.9), 1.0)


## A beam between two points, flickering: a colour around a white core.
class Beam extends Node2D:
	var from := Vector2.ZERO
	var to := Vector2.ZERO
	var width := 8.0
	var color := Color.WHITE

	func _process(_delta: float) -> void:
		queue_redraw()

	func _draw() -> void:
		var w := width + randf_range(-1.5, 1.5)
		draw_line(from, to, Color(color, 0.55), w + 4.0)
		draw_line(from, to, color, w)
		draw_line(from, to, Color.WHITE, maxf(1.0, w * 0.4))
		draw_circle(to, w * 0.9, Color.WHITE)


static func play_fall(from: Node) -> void:
	var movie := VorathFall.new()
	Cutscene.hold()
	await Transition.fade_out(0.3)
	from.get_tree().root.add_child(movie)
	await movie._run()
	Cutscene.release()
	movie.queue_free()


func _ready() -> void:
	super._ready()
	_fx.scale = Vector2.ONE  # the movie's actors are native size; so are its effects
	_caption.position.y = 160  # under the actors' feet


func _local(at: Vector2) -> Vector2:
	return at


func _run() -> void:
	await get_tree().process_frame
	Music.play("vorath_fall", "vorath")
	_start_ms = Time.get_ticks_msec()
	Transition.fade_in(0.4)
	await _the_light()
	await _looming()
	await _vael()
	await _ryn()
	await _lyra()
	await _silas()
	await _frank_and_the_end()
	await Transition.fade_out(0.3 if _skipped else 1.5)
	Music.stop(0.5)
	_black.color.a = 1.0


# ------------------------------------------------------------------ actors

## An actor from a 16-bit sheet, its feet (the frame's anchor) at `feet`.
func _hd(who: String, feet: Vector2, pose := "ready") -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = load("res://assets/movie/%s_hd.png" % who)
	s.centered = false
	s.hframes = SHEETS[who].size()
	s.set_meta("who", who)
	s.set_meta("anchor", Vector2(90, 116) if who == "frank" else Vector2(70, 100))
	s.position = feet - s.get_meta("anchor")
	_stage.add_child(s)
	_pose(s, pose)
	return s


func _pose(s: Sprite2D, pose: String) -> void:
	if is_instance_valid(s):
		s.frame = SHEETS[s.get_meta("who")].find(pose)


## Poses in a row: [[pose, seconds], ...].
func _seq(s: Sprite2D, steps: Array) -> Tween:
	var t := s.create_tween()
	for step: Array in steps:
		t.tween_callback(_pose.bind(s, step[0]))
		t.tween_interval(step[1])
	return t


func _move(s: Sprite2D, feet: Vector2, seconds: float, ease_type := Tween.EASE_OUT) -> Tween:
	var t := s.create_tween()
	t.tween_property(s, "position", feet - (s.get_meta("anchor") as Vector2), seconds).set_ease(ease_type).set_trans(Tween.TRANS_QUAD)
	return t


## A new shot: the chamber and Vorath in `pose`.
func _scene(pose := "loom_a", looming := true) -> void:
	_clear()
	_bg = _image("res://assets/movie/chamber.png")
	_v = Sprite2D.new()
	_v.texture = load("res://assets/movie/vorath_hd.png")
	_v.centered = false
	_v.hframes = SHEETS["vorath"].size()
	_v.set_meta("who", "vorath")
	_v.position = Vector2(4, -2)
	_stage.add_child(_v)
	_pose(_v, pose)
	if looming:
		_loom = _v.create_tween().set_loops()
		_loom.tween_callback(_pose.bind(_v, "loom_b")).set_delay(0.45)
		_loom.tween_callback(_pose.bind(_v, "loom_a")).set_delay(0.45)
	_cut_in(0.15)


func _vorath_pose(pose: String) -> void:
	if _loom != null and _loom.is_valid():
		_loom.kill()
	_pose(_v, pose)


func _wait(seconds: float) -> void:
	if not _skipped:
		await get_tree().create_timer(seconds).timeout


## A blow lands on Vorath: light, a jolt, the screen shakes.
func _hit(pal: String, radius := 18.0, flash := 0.4, at := CHEST, sound := "hit") -> void:
	if not is_instance_valid(_v):
		return
	Sfx.play(sound)
	_fx.burst(at, BattleFx.PALETTES[pal], radius, 0.35)
	_fx.shake(radius / 5.0, 0.2)
	_white(flash, 0.2, BattleFx.PALETTES[pal][1])
	var t := _v.create_tween()
	t.tween_property(_v, "modulate", Color(3, 3, 3), 0.04)
	t.tween_property(_v, "modulate", Color.WHITE, 0.12)
	var jolt := _v.create_tween()
	jolt.tween_property(_v, "position:x", 4.0 - radius / 5.0, 0.04)
	jolt.tween_property(_v, "position:x", 4.0, 0.16)


## The picture tears: thin strips of void flick across the screen.
func _tear(count: int) -> void:
	for i in count:
		var strip := ColorRect.new()
		strip.color = [VIOLET, LILAC, Color.BLACK][randi() % 3]
		strip.size = Vector2(randf_range(60, 320), randi_range(1, 3))
		strip.position = Vector2(randf_range(-40, 260), randf_range(0, 180))
		_stage.add_child(strip)
		var t := strip.create_tween()
		t.tween_property(strip, "modulate:a", 0.0, randf_range(0.08, 0.2))
		t.tween_callback(strip.queue_free)


## A cut through the air, there and gone.
func _cut(from: Vector2, to: Vector2, color: Color) -> void:
	var cut := Line2D.new()
	cut.points = PackedVector2Array([from, to])
	cut.default_color = color
	cut.width = 5.0
	_stage.add_child(cut)
	var core := Line2D.new()
	core.points = cut.points
	core.width = 1.0
	cut.add_child(core)
	var t := cut.create_tween()
	t.tween_property(cut, "width", 0.0, 0.22)
	t.tween_callback(cut.queue_free)


func _beam(from: Vector2, to: Vector2, color: Color, width := 8.0) -> Beam:
	var beam := Beam.new()
	beam.from = from
	beam.to = to
	beam.color = color
	beam.width = width
	_stage.add_child(beam)
	return beam


func _orb(at: Vector2) -> Orb:
	var orb := Orb.new()
	orb.position = at
	_stage.add_child(orb)
	return orb


# ------------------------------------------------------------------ the shots

func _the_light() -> void:
	_clear()
	_bg = _image("res://assets/movie/chamber.png")
	_cut_in(0.3)
	var olds: Array = []
	for who: String in HOME:
		var s := _hero(who.capitalize(), Vector2(HOME[who], FLOOR + (2.0 if who in ["ryn", "silas"] else 0.0)))
		s.flip_h = true
		olds.append(s)
	_show(_caption, "Four pure souls, at the end of the world.")
	await _at(1.5)
	if _skipped:
		return
	Sfx.play("holy")
	for who: String in HOME:
		_fx.pillar(Vector2(HOME[who], FLOOR - 20), BattleFx.PALETTES["holy"], true, 0.8)
	await _at(2.1)
	if _skipped:
		return
	_white(1.0, 0.6)
	for s: Node in olds:
		s.queue_free()
	for who: String in HOME:
		_hd(who, Vector2(HOME[who], FLOOR + (2.0 if who in ["ryn", "silas"] else 0.0)))
		_fx.sparkles(Vector2(HOME[who], FLOOR - 40), BattleFx.PALETTES["holy"], true, 0.9)
	_show(_caption, "And the light answers.")
	await _at(T_LOOM - 0.2)
	_cut_out(0.2)


func _looming() -> void:
	await _at(T_LOOM)
	if _skipped:
		return
	_scene()
	for who: String in HOME:
		_hd(who, Vector2(HOME[who], FLOOR + (2.0 if who in ["ryn", "silas"] else 0.0)))
	_show(_caption, "Vorath: You are too late. It is already written.")
	await _at(T_LOOM + 1.9)
	if _skipped:
		return
	_vorath_pose("charge")
	Sfx.play("spell")
	var orb := _orb(Vector2(80, 16))
	orb.create_tween().tween_property(orb, "r", 15.0, 2.0)
	for i in 8:
		await _at(T_LOOM + 2.0 + i * 0.25)
		if _skipped:
			return
		_tear(2 + i / 2)
		_fx.shake(1.0 + i * 0.3, 0.2)
	await _at(T_VAEL - 0.15)
	_cut_out(0.15)


func _vael() -> void:
	await _at(T_VAEL)
	if _skipped:
		return
	_scene("unleash", false)
	var vael := _hd("vael", Vector2(236, FLOOR), "guard")
	var shield := Vector2(222, 108)
	Sfx.play("spell")
	var beam := _beam(HANDS, shield, VIOLET, 9.0)
	_move(vael, Vector2(246, FLOOR), 1.5, Tween.EASE_IN)
	for i in 7:
		await _at(T_VAEL + 0.1 + i * 0.2)
		if _skipped:
			return
		beam.to = vael.position + Vector2(56, 54)
		_fx.burst(beam.to, BattleFx.PALETTES["shield"], 12.0, 0.25)
		_fx.shake(2.0, 0.15)
		_tear(1)
	beam.queue_free()
	_white(0.5, 0.25, LILAC)
	_vorath_pose("loom_a")
	# the answer: across the floor, up, and down through him
	_pose(vael, "dash")
	await _move(vael, Vector2(184, FLOOR), 0.3).finished
	if _skipped:
		return
	_seq(vael, [["windup", 0.22], ["leap", 0.16], ["slash", 0.07], ["impact", 0.9], ["hold", 1.0]])
	await _wait(0.22)
	_move(vael, Vector2(150, FLOOR), 0.22, Tween.EASE_IN)
	await _wait(0.24)
	if _skipped:
		return
	_fx.pillar(CHEST, BattleFx.PALETTES["holy"], false, 0.6)
	_hit("holy", 30.0, 0.9, CHEST, "holy")
	_vorath_pose("stagger")
	await _wait(0.5)
	_vorath_pose("loom_a")
	await _at(T_RYN - 0.15)
	_cut_out(0.15)


func _ryn() -> void:
	await _at(T_RYN)
	if _skipped:
		return
	_scene()
	var ryn := _hd("ryn", Vector2(340, FLOOR + 2), "dash")
	await _move(ryn, Vector2(158, FLOOR + 2), 0.45).finished
	for i in 6:  # the flurry
		if _skipped:
			return
		_pose(ryn, "jab" if i % 2 == 0 else "cross")
		_hit("fire", 10.0, 0.2, CHEST + Vector2(randf_range(-10, 10), randf_range(-12, 14)))
		await _wait(0.11)
	_pose(ryn, "kick")
	_move(ryn, Vector2(150, FLOOR - 4), 0.08)
	_hit("fire", 16.0, 0.35, CHEST + Vector2(4, 10))
	await _wait(0.32)
	if _skipped:
		return
	_pose(ryn, "upper")  # rising, and Vorath lifted with it
	_move(ryn, Vector2(148, FLOOR - 22), 0.2)
	_hit("fire", 20.0, 0.5, CHEST + Vector2(0, -14))
	var lift := _v.create_tween()
	lift.tween_property(_v, "position:y", -10.0, 0.15)
	lift.tween_property(_v, "position:y", -2.0, 0.3)
	await _wait(0.4)
	if _skipped:
		return
	_pose(ryn, "ready")
	await _move(ryn, Vector2(170, FLOOR + 2), 0.2, Tween.EASE_IN).finished
	await _wait(0.2)
	if _skipped:
		return
	_pose(ryn, "palm")
	Sfx.play("fire")
	var blast := _beam(Vector2(112, 124), CHEST, Color(1.0, 0.55, 0.16), 14.0)
	_hit("fire", 34.0, 1.0)
	_vorath_pose("stagger")
	await _wait(0.45)
	blast.queue_free()
	_pose(ryn, "hold")
	await _wait(0.4)
	_vorath_pose("loom_a")
	await _at(T_LYRA - 0.15)
	_cut_out(0.15)


func _lyra() -> void:
	await _at(T_LYRA)
	if _skipped:
		return
	_scene()
	var lyra := _hd("lyra", Vector2(340, FLOOR - 4), "glide")
	await _move(lyra, Vector2(226, FLOOR - 4), 0.5).finished
	var staff := Vector2(152, 110)
	var spells := [["fire", "fire", Color(1.0, 0.6, 0.2)], ["ice", "ice", Color(0.6, 0.9, 1.0)], ["lightning", "thunder", Color.WHITE]]
	for i in 3:
		if _skipped:
			return
		_pose(lyra, "raise")
		_fx.charge(lyra.position + Vector2(66, 14), BattleFx.PALETTES[spells[i][0]], 0.2)
		await _wait(0.22)
		_pose(lyra, "thrust")
		match i:
			0:
				await _fx.projectile(staff, CHEST, BattleFx.PALETTES["fire"], 0.14)
			1:
				_fx.crystals(CHEST, BattleFx.PALETTES["ice"], 0.5)
			2:
				_fx.bolt(CHEST, BattleFx.PALETTES["lightning"], 0.4)
		_hit(spells[i][0], 20.0, 0.55, CHEST, spells[i][1])
		await _wait(0.3)
	if _skipped:
		return
	# all three at once, down the staff
	_pose(lyra, "channel")
	_move(lyra, Vector2(226, FLOOR - 14), 0.6)
	for i in 3:
		_fx.stars(lyra.position + Vector2(40 + i * 24, 30 + (i % 2) * 20), BattleFx.PALETTES["arcane"], 0.6)
	_fx.charge(lyra.position + Vector2(30, 40), BattleFx.PALETTES["arcane"], 0.6)
	await _wait(0.65)
	if _skipped:
		return
	_pose(lyra, "unleash")
	Sfx.play("thunder")
	var beam := _beam(lyra.position + Vector2(38, 96), CHEST, Color(0.6, 0.86, 1.0), 12.0)
	_hit("arcane", 34.0, 1.0)
	_vorath_pose("stagger")
	for i in 3:
		await _wait(0.15)
		_fx.ring(CHEST, BattleFx.PALETTES[spells[i][0]], 0.5)
	beam.queue_free()
	_pose(lyra, "hold")
	await _at(T_SILAS - 0.15)
	_cut_out(0.15)


func _silas() -> void:
	await _at(T_SILAS)
	if _skipped:
		return
	_scene()
	_stage.modulate = Color(0.5, 0.45, 0.65)  # the light goes out of the room
	var red := Color(1.0, 0.27, 0.31)
	var silas := _hd("silas", Vector2(160, FLOOR + 2), "slash_a")
	silas.visible = false
	# [feet, pose, mirrored, the cut's ends]
	var strikes := [
		[Vector2(160, FLOOR + 2), "slash_a", false, Vector2(140, 34), Vector2(30, 126)],
		[Vector2(8, FLOOR - 30), "slash_b", true, Vector2(14, 44), Vector2(138, 112)],
		[Vector2(164, FLOOR - 6), "slash_b", false, Vector2(146, 108), Vector2(26, 52)],
	]
	for i in 3:
		await _at(T_SILAS + 0.5 + i * 0.4)
		if _skipped:
			return
		silas.flip_h = strikes[i][2]
		silas.position = (strikes[i][0] as Vector2) - (Vector2(58, 100) if silas.flip_h else Vector2(70, 100))
		_pose(silas, strikes[i][1])
		silas.visible = true
		_cut(strikes[i][3], strikes[i][4], red)
		_hit("shadow", 12.0, 0.3, CHEST + Vector2(0, -10 + i * 10), "attack")
		await _wait(0.2)
		silas.visible = false
	await _at(T_SILAS + 2.0)
	if _skipped:
		return
	silas.flip_h = false  # and from above
	silas.position = Vector2(150, 30) - Vector2(70, 100)
	_pose(silas, "plunge")
	silas.visible = true
	await _move(silas, Vector2(128, FLOOR - 8), 0.22, Tween.EASE_IN).finished
	_pose(silas, "impact")
	silas.position = Vector2(128, FLOOR + 2) - Vector2(70, 100)
	_stage.modulate = Color.WHITE
	_cut(Vector2(96, 20), Vector2(70, 140), red)
	_hit("shadow", 32.0, 1.0, CHEST, "attack")
	_white(0.8, 0.3, red)
	_vorath_pose("stagger")
	await _wait(0.9)
	_pose(silas, "hold")
	await _at(T_FRANK - 0.15)
	_cut_out(0.15)


func _frank_and_the_end() -> void:
	await _at(T_FRANK)
	if _skipped:
		return
	_scene("stagger", false)
	var party := {}
	var poses := {"vael": "guard", "ryn": "ready", "lyra": "brace", "silas": "ready"}
	for who: String in HOME:
		party[who] = _hd(who, Vector2(BEHIND[who], FLOOR + (2.0 if who in ["ryn", "silas"] else 0.0)), poses[who])
	await _at(T_FRANK + 0.6)
	if _skipped:
		return
	_vorath_pose("charge")
	_title.add_theme_color_override("font_color", Color(0.95, 0.3, 0.75))
	_title.position = Vector2(0, 132)
	_show(_title, "ENOUGH.")
	_fx.shake(6.0, 0.5)
	Sfx.play("thunder")
	var orb := _orb(Vector2(80, 14))
	orb.create_tween().tween_property(orb, "r", 30.0, 1.9)
	var frank_old := _hero("frank", Vector2(340, FLOOR))
	frank_old.flip_h = true
	for i in 8:
		await _at(T_FRANK + 0.8 + i * 0.22)
		if _skipped:
			return
		_tear(3 + i)
		_fx.shake(2.0 + i * 0.4, 0.2)
		if i == 2:
			_show(_title, "")
			_walk(frank_old, 186.0, 1.5)
	await _at(T_FRANK + 2.7)
	if _skipped:
		return
	_vorath_pose("unleash")  # the Final Unraveling, loosed
	Sfx.play("spell")
	var fly := orb.create_tween().set_parallel()
	fly.tween_property(orb, "position", Vector2(132, 92), 1.1).set_ease(Tween.EASE_IN)
	fly.tween_property(orb, "r", 40.0, 1.1)
	await _at(T_FRANK + 3.3)
	if _skipped:
		return
	_white(1.0, 0.7, Color(1.0, 0.95, 0.75))  # the merchant, set down
	Sfx.play("holy")
	frank_old.queue_free()
	var frank := _hd("frank", Vector2(178, FLOOR - 6), "spread")
	await _at(T_FRANK + 3.85)
	if _skipped:
		return
	_pose(frank, "ward")
	_show(_caption, "%s: Not this one, Vorath. This one gets to live." % GameManager.FRANK_TRUE_NAME)
	var wall := Vector2(150, 92)
	for i in 10:  # the Unraveling grinds against the wall of light
		await _at(T_FRANK + 4.0 + i * 0.22)
		if _skipped:
			return
		_pose(frank, "strain" if i % 2 else "ward")
		orb.position = Vector2(132 + randf_range(-2, 2), 92 + randf_range(-2, 2))
		_fx.burst(wall + Vector2(0, randf_range(-26, 26)), BattleFx.PALETTES["holy"], 12.0, 0.25)
		_fx.shake(2.5, 0.2)
		_tear(2)
	await _at(T_FRANK + 6.3)
	if _skipped:
		return
	_pose(frank, "spread")  # and throws it back
	Sfx.play("holy")
	_white(1.0, 0.6)
	_fx.ring(wall, BattleFx.PALETTES["holy"], 0.6)
	var gone := orb.create_tween().set_parallel()
	gone.tween_property(orb, "r", 0.0, 0.3)
	gone.tween_property(orb, "position", CHEST, 0.3)
	gone.chain().tween_callback(orb.queue_free)
	_vorath_pose("stagger")
	_show(_caption, "")

	# ---- the end: his light on the four, and the four on Vorath
	await _at(T_FINAL)
	if _skipped:
		return
	_pose(frank, "bless")  # he rises behind them; they step out into the room
	_stage.move_child(frank, 2)
	_move(frank, Vector2(272, 90), 0.6)
	Sfx.play("level_up")
	for who: String in HOME:
		var hero: Sprite2D = party[who]
		_pose(hero, "ready")
		_move(hero, Vector2(HOME[who], FLOOR + (2.0 if who in ["ryn", "silas"] else 0.0)), 0.4)
		_fx.pillar(Vector2(HOME[who], FLOOR - 40), BattleFx.PALETTES["holy"], true, 0.8)
		hero.create_tween().tween_property(hero, "modulate", Color(1.35, 1.3, 1.1), 0.5)
	var silas: Sprite2D = party["silas"]
	var ryn: Sprite2D = party["ryn"]
	var lyra: Sprite2D = party["lyra"]
	var vael: Sprite2D = party["vael"]
	# Silas, from above
	await _at(T_FINAL + 1.1)
	if _skipped:
		return
	silas.position = Vector2(160, 10) - Vector2(70, 100)
	_pose(silas, "plunge")
	await _move(silas, Vector2(120, FLOOR - 60), 0.2, Tween.EASE_IN).finished
	_cut(Vector2(120, 14), Vector2(64, 130), Color(1.0, 0.27, 0.31))
	_hit("shadow", 24.0, 0.6, CHEST + Vector2(0, -12), "attack")
	_pose(silas, "impact")
	_move(silas, Vector2(30, FLOOR + 2), 0.25)  # through him, and out the far side
	_stage.move_child(silas, 1)
	# Ryn, both palms
	await _at(T_FINAL + 1.7)
	if _skipped:
		return
	_pose(ryn, "dash")
	await _move(ryn, Vector2(202, FLOOR + 2), 0.25).finished
	_pose(ryn, "palm")
	Sfx.play("fire")
	var blast := _beam(Vector2(144, 124), CHEST + Vector2(0, 14), Color(1.0, 0.55, 0.16), 14.0)
	_hit("fire", 28.0, 0.7, CHEST + Vector2(0, 14), "fire")
	_vorath_pose("cracked")
	# Lyra, from on high
	await _at(T_FINAL + 2.4)
	blast.queue_free()
	if _skipped:
		return
	_pose(ryn, "hold")
	_pose(lyra, "channel")
	await _move(lyra, Vector2(HOME["lyra"], FLOOR - 12), 0.35).finished
	_pose(lyra, "unleash")
	Sfx.play("thunder")
	var ray := _beam(lyra.position + Vector2(38, 96), CHEST + Vector2(0, -8), Color(0.6, 0.86, 1.0), 12.0)
	_fx.bolt(CHEST, BattleFx.PALETTES["lightning"], 0.4)
	_hit("arcane", 28.0, 0.7, CHEST + Vector2(0, -8), "thunder")
	# Vael, last: the long run, the leap, the blade all the way down
	await _at(T_FINAL + 3.2)
	ray.queue_free()
	if _skipped:
		return
	_pose(lyra, "hold")
	_pose(vael, "dash")
	await _move(vael, Vector2(176, FLOOR), 0.3, Tween.EASE_IN).finished
	_pose(vael, "windup")
	await _wait(0.28)
	_pose(vael, "leap")
	await _move(vael, Vector2(160, FLOOR - 26), 0.2).finished
	_pose(vael, "slash")
	await _move(vael, Vector2(146, FLOOR), 0.07, Tween.EASE_IN).finished
	if _skipped:
		return
	_pose(vael, "impact")
	# the frame holds: white, silence
	Music.stop(0.05)
	Sfx.play("holy")
	_flash.color = Color(1, 1, 1, 1)
	_vorath_pose("shatter")
	_stage.modulate = Color(0.45, 0.4, 0.6)
	_v.modulate = Color(2.2, 2.2, 2.2)
	await _wait(0.12)
	_tween().tween_property(_flash, "color:a", 0.0, 0.5)
	await _wait(1.0)
	if _skipped:
		return
	# and he comes apart
	_stage.modulate = Color.WHITE
	Sfx.play("thunder")
	_fx.shake(8.0, 1.2)
	var end := _v.create_tween().set_parallel()
	end.tween_property(_v, "modulate", Color(4, 4, 4, 0), 1.8).set_ease(Tween.EASE_IN)
	end.tween_property(_v, "position:y", -16.0, 1.8)
	for i in 12:
		if _skipped:
			return
		var at := CHEST + Vector2(randf_range(-36, 36), randf_range(-50, 60))
		_fx.pillar(at, BattleFx.PALETTES["holy"], true, 0.7)
		_fx.burst(at, BattleFx.PALETTES["holy"], randf_range(10, 26), 0.4)
		_cut(CHEST, CHEST + Vector2.from_angle(randf() * TAU) * randf_range(60, 150), Color(1.0, 0.89, 0.5))
		if i % 3 == 0:
			_white(0.5, 0.2)
			Sfx.play("hit")
		await _wait(0.15)
	_white(1.0, 2.2)
	Sfx.play("victory")
	_bg.modulate = Color(1.6, 1.45, 1.25)  # the void gone out of the stone
	_pose(vael, "hold")
	_pose(frank, "spread")
	for who: String in HOME:
		party[who].modulate = Color.WHITE
	_show(_caption, "The Architect falls, and the void lets go of the world.")
	for i in 8:
		await _wait(0.35)
		if _skipped:
			return
		_fx.sparkles(Vector2(randf_range(20, 300), randf_range(20, 120)), BattleFx.PALETTES["holy"], false, 1.0)
	await _at(T_OVER)
