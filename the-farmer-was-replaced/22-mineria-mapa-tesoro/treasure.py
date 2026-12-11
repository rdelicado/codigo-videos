# Treasure map: find it under the basalt, read it and follow it to the chest.
dirs = {"N": North, "E": East, "S": South, "W": West}
steps = {"N": (0, 1, 0), "E": (1, 0, 0), "S": (0, -1, 0), "W": (-1, 0, 0), "D": (0, 0, -1)}

def go_to(x, y):
	while get_pos_x() != x:
		move(East)
	while get_pos_y() != y:
		move(North)

# Dig down to the basalt, which tells where the map is, then dig down to the map and read it.
def find_map():
	while get_ground_type() != Grounds.Basalt:
		dig()
	map_pos = measure()             # a tuple: (x, y) of the map, just below the basalt
	go_to(map_pos[0], map_pos[1])
	while get_ground_type() != Grounds.Treasure_Map:
		dig()
	return measure()                # the path: a string of N, E, S, W and D

# Letter by letter: D digs down (the first D digs into the map), any other letter is a direction.
def follow(path):
	for letter in path:
		if letter == "D":
			dig()
		else:
			move(dirs[letter])
	harvest()                       # the chest: gold = letters + 1

# The same path without its loops: when a block comes back, everything walked since its first visit is dropped.
def shortcut(path):
	pos = (get_pos_x(), get_pos_y(), 0)
	kept = [pos]        # blocks we keep, in order
	place = {pos: 0}    # block -> its place in kept
	letters = []        # letters we keep
	for letter in path:
		s = steps[letter]
		pos = (pos[0] + s[0], pos[1] + s[1], pos[2] + s[2])   # x, y and depth
		if pos in place:              # been here before: the loop since then is not needed
			k = place[pos]
			while len(kept) > k + 1:
				place.pop(kept.pop())
				letters.pop()
		else:
			place[pos] = len(kept)
			kept.append(pos)
			letters.append(letter)
	return letters
