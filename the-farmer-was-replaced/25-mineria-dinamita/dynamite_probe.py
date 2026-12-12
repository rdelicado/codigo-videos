# One simulated farm: s = seed, way = "blind", "rules" or "compare".
import dynamite
import sweeper
guesses = []
def nothing(clues, safe):
	return
clear()
dynamite.uncover()
z = get_pos_z()
t = get_time()
if way == "blind":
	for tile in dynamite.all_tiles():
		if sweeper.open_tile(tile):
			break
else:
	done = False
	while not done:
		known = len(sweeper.live)
		safe = set()
		clues = []
		for tile in sweeper.numbers:
			clue = sweeper.get_clue(tile)
			sweeper.settle(clue[0], clue[1], safe)
			clues.append(clue)
		if way == "compare" and len(safe) == 0 and len(sweeper.live) == known:
			sweeper.compare(clues, safe)
			if len(safe) > 0 or len(sweeper.live) > known:
				guesses.append("c")
		if len(safe) == 0 and len(sweeper.live) == known:
			safe.add(sweeper.guess())
			guesses.append("g")
		for tile in safe:
			if sweeper.open_tile(tile):
				done = True
				break
result = "boom"
if get_ground_type() == Grounds.Soot:
	result = "solved"
quick_print("seed", s, way, result, "dynamite", num_items(Items.Dynamite), "open", len(sweeper.numbers), "live", len(sweeper.live), "layer_z", z, "down_s", t, "sweep_s", get_time() - t, "steps", guesses)
if way == "compare":
	for y in range(5, -1, -1):
		row = ""
		for x in range(6):
			if (x, y) in sweeper.live:
				row = row + " *"
			elif (x, y) in sweeper.numbers:
				row = row + " " + str(sweeper.numbers[(x, y)])
			else:
				row = row + " ?"
		quick_print("   ", row)
