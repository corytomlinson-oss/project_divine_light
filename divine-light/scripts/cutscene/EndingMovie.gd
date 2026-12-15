class_name EndingMovie
extends ActOneFinale

# The epilogue (Milestone 28d, cut to ~30s in Milestone 33): after the fall of
# Vorath (VorathFall.gd) and the farewell scene, on the finale's machinery.
# Each freed kingdom at dawn, its skyline drifting, light rising; Verdance with
# the four walking home while Frank walks on into the light; "Divine Light",
# a short credits roll, "The End". On the intro theme. Start / F3 skip.

const EPI_KINGDOM_SHOT := 3.5
const EPI_VERDANCE := 10.5
const EPI_FRANK := 13.0
const EPI_TITLE := 18.5
const EPI_CREDITS := 20.0
const EPI_CREDIT_TIME := 2.0


static func play_ending(from: Node) -> void:
	var movie := EndingMovie.new()
	from.get_tree().root.add_child(movie)
	Cutscene.hold()
	await movie._run()
	Cutscene.release()
	movie.queue_free()


func _run() -> void:
	await get_tree().process_frame
	Music.play("intro")
	_start_ms = Time.get_ticks_msec()
	# 1-3. the kingdoms at peace: the skyline drifts (nearer layers faster),
	# motes of light rise over it
	var kingdoms := ["nordveil", "duskara", "selavon"]
	var lines := ["Nordveil's fires burn warm through the long northern nights.",
			"Duskara's oasis brims, and the caravans come home.",
			"Selavon's harbor is full of sails again."]
	for k in 3:
		await _at(EPI_KINGDOM_SHOT * k)
		if _skipped:
			break
		_clear()
		var sky: Array = KingdomVictory.SKIES[kingdoms[k]]
		_stage.add_child(_sky(sky[0], sky[1]))
		var polys: Array = silhouettes(k)
		for i in polys.size():
			var p := Polygon2D.new()
			p.polygon = PackedVector2Array(polys[i])
			p.color = KingdomVictory.LANDS[kingdoms[k]].darkened(0.18 * (polys.size() - 1 - i) / maxf(1.0, polys.size() - 1))
			_stage.add_child(p)
			p.position.x = 4.0 * (i + 1)
			p.create_tween().tween_property(p, "position:x", -4.0 * (i + 1), EPI_KINGDOM_SHOT + 0.4)
		if k == 0:
			Transition.fade_in(0.6)
		_black.color.a = 1.0
		_tween().tween_property(_black, "color:a", 0.0, 0.6)
		_show(_caption, lines[k])
		for i in 4:
			_fx.sparkles(_local(Vector2(50 + i * 70 + randf_range(-10, 10), 110)), BattleFx.PALETTES["holy"], true, 1.6)
	# 4. Verdance: the four walk home; Frank walks on into the light
	await _at(EPI_VERDANCE)
	if not _skipped:
		_clear()
		_image("res://assets/ui/battle_bg_forest.png")
		_black.color.a = 1.0
		_tween().tween_property(_black, "color:a", 0.0, 0.6)
		var order := ["Vael", "Ryn", "Lyra", "Silas"]
		for i in 4:
			var s := _hero(order[i], Vector2(-24 - (3 - i) * 30, 112))
			_walk(s, 100.0 + i * 40.0, 1.4 + (3 - i) * 0.1, "down")
		_show(_caption, "And in Verdance, four pure souls finally rest.")
	await _at(EPI_FRANK)
	if not _skipped:
		var frank := _hero("frank", Vector2(240, 112))
		frank.flip_h = false
		_walk(frank, 330.0, 3.0, "right")
		_tween().tween_property(frank, "modulate", Color(3, 3, 3, 0), 3.0)
		_show(_caption, "%s walks on into the light, whistling an old merchant's tune." % GameManager.FRANK_TRUE_NAME)
	# 5. the title, the credits, The End
	await _at(EPI_TITLE)
	if not _skipped:
		_clear()
		_image("res://assets/movie/intro_title.png")
		_white(0.9, 0.8)
		_show(_title, "Divine Light")
		_show(_caption, "")
	var credits := ["A game by Cory Tomlinson", "Story, design and direction: Cory Tomlinson",
			"Built with Claude", "Thank you for playing."]
	for i in credits.size():
		await _at(EPI_CREDITS + i * EPI_CREDIT_TIME)
		if _skipped:
			break
		_show(_caption, credits[i])
	await _at(EPI_CREDITS + credits.size() * EPI_CREDIT_TIME)
	if not _skipped:
		_show(_caption, "")
		_show(_title, "The End")
	await _at(EPI_CREDITS + credits.size() * EPI_CREDIT_TIME + 2.5)
	await Transition.fade_out(0.4 if _skipped else 1.5)
	Music.stop(0.5 if _skipped else 1.5)
	_black.color.a = 1.0
