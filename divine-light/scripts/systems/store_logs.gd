class_name StoreLogs
extends Node
## Sends a game's log files to the Handheld Store, for testing. Copy this file into the game.
## The player has to ask for it: call it from a menu option, never by itself.
## It checks that the store answers first, so away from home it sends nothing and keeps the logs for later.
##
##     var logs := StoreLogs.new()
##     add_child(logs)
##     status.text = "Sending..."
##     status.text = await logs.send("beastbound", "user://playtests")
##     logs.queue_free()
##
## Android needs permissions/internet=true in export_presets.cfg.

const STORE := "http://192.168.4.106:8090"
const SENT := "user://sent_logs.json"   # what was sent, by path, with its size


## Sends every log in the folder that is new or has grown. Returns a line to show the player.
func send(game: String, folder: String, endings: Array = ["jsonl", "log", "txt"], store := STORE) -> String:
	var saved: Variant = JSON.parse_string(FileAccess.get_file_as_string(SENT)) if FileAccess.file_exists(SENT) else null
	var sent: Dictionary = saved if saved is Dictionary else {}
	if not await reachable(store):
		return "Can't reach the store, so nothing was sent. Your logs are kept. Try again on your home Wi-Fi."
	var http := HTTPRequest.new()
	http.timeout = 15
	add_child(http)
	var count := 0
	var problem := ""
	for name in DirAccess.get_files_at(folder):
		if not name.get_extension() in endings:
			continue
		var path := folder.path_join(name)
		var body := FileAccess.get_file_as_bytes(path)
		if body.is_empty() or int(sent.get(path, -1)) == body.size():
			continue
		var url := "%s/api/v1/logs/%s/%s?device=%s" % [store, game, name.uri_encode(), OS.get_model_name().uri_encode()]
		var error := http.request_raw(url, ["Content-Type: application/octet-stream"], HTTPClient.METHOD_PUT, body)
		if error != OK:
			problem = "Couldn't start sending (error %d)." % error
			break
		var reply: Array = await http.request_completed   # result, status, headers, body
		if reply[0] != HTTPRequest.RESULT_SUCCESS:
			problem = "Lost the store partway. Try again on your home Wi-Fi."
			break
		if reply[1] != 204:
			var answer: Variant = JSON.parse_string(reply[3].get_string_from_utf8())
			problem = str(answer.detail) if answer is Dictionary and answer.has("detail") else "The store said no (%d)." % reply[1]
			break
		sent[path] = body.size()
		count += 1
	http.queue_free()
	if count > 0:
		var file := FileAccess.open(SENT, FileAccess.WRITE)
		if file:
			file.store_string(JSON.stringify(sent))
	if problem != "":
		return problem if count == 0 else "Sent %d, then stopped. %s" % [count, problem]
	return "No new logs to send." if count == 0 else "Sent %d log%s." % [count, "" if count == 1 else "s"]


## Whether the store answers. Another network can have something else at this address, or a sign-in page
## that answers for everything, so only the store's own reply counts.
func reachable(store := STORE) -> bool:
	var http := HTTPRequest.new()
	http.timeout = 4
	http.max_redirects = 0
	http.body_size_limit = 10000
	add_child(http)
	var ok := false
	if http.request(store + "/health") == OK:
		var reply: Array = await http.request_completed   # result, status, headers, body
		if reply[0] == HTTPRequest.RESULT_SUCCESS and reply[1] == 200:
			var json := JSON.new()   # unlike parse_string, it doesn't log an error for a web page
			ok = json.parse(reply[3].get_string_from_utf8()) == OK and json.data is Dictionary and json.data.get("ok") == true
	http.queue_free()
	return ok
