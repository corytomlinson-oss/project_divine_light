class_name ShopMenu
extends CanvasLayer

# A shop screen (Milestone 20a: Frank's stall in Verdance). Two tabs, Buy and
# Sell (left / right; selling added 2026-12-06). A buys or sells one, B leaves.
# Shows your gold, how many you own, and what the selected item does.
#
#   await ShopMenu.open(self, [{"item": "Potion", "price": 20}, ...])

signal closed

const ITEM_TEXT := {
	"Potion": "Restores 50 HP to one ally.",
	"Hi-Potion": "Restores 220 HP to one ally.",
	"Hi-Ether": "Restores 80 MP to one ally.",
	"Elixir": "Fully restores one ally's HP and MP.",
	"Ether": "Restores 30 MP to one ally.",
	"Antidote": "Cures poison.",
	"Phoenix Feather": "Revives a fallen ally at 1/4 HP. (In battle.)",
}
const MAX_STACK := 99

## Shops that sell what you no longer need (Cory, 2026-12-06): left / right
## switches between Buy and Sell. You get half of the lowest price any shop
## asks; gear no shop sells (chest finds, set pieces) is valued by its stats.
const TOWN_SCRIPTS: Array = [
	"res://scripts/town/Town.gd", "res://scripts/town/Edenmere.gd", "res://scripts/town/Nordveil.gd",
	"res://scripts/town/Duskara.gd", "res://scripts/town/Selavon.gd", "res://scripts/town/Threshold.gd",
]
const ROWS := 11  # visible list rows under the Buy / Sell tabs

static var _price_table: Dictionary = {}

var _stock: Array = []
var _selling := false
var _index := 0
var _scroll := 0
var _list := Panel.new()
var _tabs: Array = []
var _rows: Array = []
var _prices: Array = []
var _cursor := MenuCursor.new()
var _gold_label := Label.new()
var _owned_label := Label.new()
var _info_label := Label.new()
var _empty_label := Label.new()
var _opened_frame := 0


## Opens the shop over the current scene and waits until it closes.
static func open(from: Node, stock: Array) -> void:
	var shop := ShopMenu.new()
	shop._stock = stock
	# Like the pause menu: the map is paused underneath, the shop keeps running.
	shop.process_mode = Node.PROCESS_MODE_ALWAYS
	var tree := from.get_tree()
	tree.current_scene.add_child(shop)
	tree.paused = true
	await shop.closed
	tree.paused = false


## What a shop pays for one of `item`.
static func sell_price(item: String) -> int:
	if _price_table.is_empty():
		for path in TOWN_SCRIPTS:
			var script: Script = load(path)
			for value in script.get_script_constant_map().values():
				if value is Array:
					for entry in value:
						if entry is Dictionary and entry.has("item") and entry.has("price"):
							var known: int = _price_table.get(entry["item"], 1 << 30)
							_price_table[entry["item"]] = mini(known, int(entry["price"]))
	if _price_table.has(item):
		return maxi(1, int(_price_table[item]) / 2)
	if Equipment.DEFS.has(item):
		var d: Dictionary = Equipment.DEFS[item]
		var points: float = 0.0
		for key in ["atk", "def", "int", "res", "agi"]:
			points += float(d.get(key, 0))
		points += float(d.get("hp", 0)) / 10.0 + float(d.get("mp", 0)) / 5.0
		return maxi(10, int(points * points))  # half of a 2 * points^2 buying price
	return 5


func _ready() -> void:
	layer = 20
	_opened_frame = Engine.get_process_frames()
	_list.position = Vector2(4, 4)
	add_child(_list)
	_tabs = [_label(_list, "  Buy", Vector2(8, 4), 60), _label(_list, "  Sell", Vector2(68, 4), 60)]
	for i in ROWS:
		_rows.append(_label(_list, "", Vector2(8, 16 + i * 10), 150))
		_prices.append(_label(_list, "", Vector2(140, 16 + i * 10), 52, HORIZONTAL_ALIGNMENT_RIGHT))
	_empty_label = _label(_list, "  Nothing to sell.", Vector2(8, 16), 180)
	var side := Panel.new()
	side.position = Vector2(208, 4)
	side.size = Vector2(108, 38)
	add_child(side)
	_gold_label.position = Vector2(8, 4)
	_gold_label.size = Vector2(92, 10)
	_gold_label.add_theme_color_override("font_color", Color(0.91, 0.77, 0.35))
	side.add_child(_gold_label)
	_owned_label.position = Vector2(8, 16)
	_owned_label.size = Vector2(92, 10)
	side.add_child(_owned_label)
	var info := Panel.new()
	info.position = Vector2(4, 140)
	info.size = Vector2(312, 36)
	add_child(info)
	_info_label.position = Vector2(8, 5)
	_info_label.size = Vector2(296, 26)
	_info_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	info.add_child(_info_label)
	add_child(_cursor)
	_refresh()


func _label(parent: Control, text: String, pos: Vector2, width: float, align := HORIZONTAL_ALIGNMENT_LEFT) -> Label:
	var label := Label.new()
	label.text = text
	label.position = pos
	label.size = Vector2(width, 10)
	label.horizontal_alignment = align
	parent.add_child(label)
	return label


## The current list: [{item, price}], the shop's stock or what you can sell.
func _entries() -> Array:
	if not _selling:
		return _stock
	var out: Array = []
	var names: Array = GameManager.inventory.keys()
	names.sort()
	for item in names:
		if int(GameManager.inventory[item]) > 0:
			out.append({"item": item, "price": sell_price(item)})
	return out


func _refresh() -> void:
	_gold_label.text = "%d gold" % GameManager.gold
	var entries := _entries()
	_index = clampi(_index, 0, maxi(0, entries.size() - 1))
	_scroll = clampi(_scroll, maxi(0, _index - ROWS + 1), _index)
	_list.size = Vector2(200, 20 + 10 * clampi(entries.size(), 1, ROWS))
	for t in 2:
		var active: bool = (t == 1) == _selling
		_tabs[t].modulate = Color(0.91, 0.77, 0.35) if active else Color(0.55, 0.55, 0.62)
	_empty_label.visible = entries.is_empty()
	for r in ROWS:
		var i: int = _scroll + r
		var shown: bool = i < entries.size()
		_rows[r].visible = shown
		_prices[r].visible = shown
		if not shown:
			continue
		var entry: Dictionary = entries[i]
		var text := "  " + String(entry["item"])
		if _selling:
			text += " x%d" % int(GameManager.inventory.get(entry["item"], 0))
		_rows[r].text = text
		_prices[r].text = "%dg" % int(entry["price"])
		var usable: bool = _selling or GameManager.gold >= int(entry["price"])
		_rows[r].modulate = Color.WHITE if usable else Color(0.55, 0.55, 0.62)
	if entries.is_empty():
		_owned_label.text = ""
		_info_label.text = "Left / right: switch between Buy and Sell."
		_cursor.target = _tabs[1]
		return
	var item: String = entries[_index]["item"]
	_owned_label.text = "Owned: %d" % int(GameManager.inventory.get(item, 0))
	_info_label.text = _describe(item)
	_cursor.target = _rows[_index - _scroll]


func _describe(item: String) -> String:
	if ITEM_TEXT.has(item):
		return ITEM_TEXT[item]
	if not Equipment.DEFS.has(item):
		return ""
	var text := Equipment.describe(item)
	var set_id: String = Equipment.DEFS[item].get("set_id", "")
	if set_id != "":
		text += ". " + String(Equipment.SET_BONUSES[set_id]["name"]) + ": " + String(Equipment.SET_BONUSES[set_id].get("desc", "buff skills last 1 extra round"))
	return text


func _process(_delta: float) -> void:
	if Engine.get_process_frames() == _opened_frame:
		return
	var count := _entries().size()
	if UiInput.nav(&"left") or UiInput.nav(&"right"):
		Sfx.play("menu_move")
		_selling = not _selling
		_index = 0
		_scroll = 0
		_refresh()
	elif count > 0 and (UiInput.nav(&"down") or UiInput.nav(&"up")):
		Sfx.play("menu_move")
		_index = posmod(_index + (1 if UiInput.nav(&"down") else -1), count)
		_refresh()
	elif count > 0 and Input.is_action_just_pressed("confirm"):
		if _selling:
			_sell()
		else:
			_buy()
	elif Input.is_action_just_pressed("cancel"):
		Sfx.play("menu_cancel")
		closed.emit()
		queue_free()


func _buy() -> void:
	var item: String = _stock[_index]["item"]
	var price: int = int(_stock[_index]["price"])
	var owned := int(GameManager.inventory.get(item, 0))
	if GameManager.gold < price or owned >= MAX_STACK:
		Sfx.play("menu_cancel")
		return
	GameManager.gold -= price
	GameManager.inventory[item] = owned + 1
	Sfx.play("equip" if Equipment.DEFS.has(item) else "item")
	_refresh()


func _sell() -> void:
	var entry: Dictionary = _entries()[_index]
	var item: String = entry["item"]
	var owned := int(GameManager.inventory.get(item, 0))
	if owned <= 0:
		return
	GameManager.gold += int(entry["price"])
	if owned == 1:
		GameManager.inventory.erase(item)
	else:
		GameManager.inventory[item] = owned - 1
	Sfx.play("item")
	_refresh()
