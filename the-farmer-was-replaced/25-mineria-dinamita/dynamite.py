# What both ways need: moving, reaching the dynamite and looking at the tiles around one.
def go_to(tile):
	while get_pos_x() < tile[0]:
		move(East)
	while get_pos_x() > tile[0]:
		move(West)
	while get_pos_y() < tile[1]:
		move(North)
	while get_pos_y() > tile[1]:
		move(South)

def all_tiles():
	tiles = []
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			tiles.append((x, y))
	return tiles

# Every tile down to its dynamite block: the whole layer in sight.
def uncover():
	for tile in all_tiles():
		go_to(tile)
		while get_ground_type() != Grounds.Dynamite:
			dig()

# The neighbours of a tile, up to eight.
def around(tile):
	near = []
	for x in range(tile[0] - 1, tile[0] + 2):
		for y in range(tile[1] - 1, tile[1] + 2):
			if (x, y) != tile and (x, y) in farm:
				near.append((x, y))
	return near

farm = set()
for tile in all_tiles():
	farm.add(tile)
