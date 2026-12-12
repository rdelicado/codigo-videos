# What both ways need: moving, reaching the layer and knowing if there is a mushroom below.
def go_to(x, y):
	while get_pos_x() < x:
		move(East)
	while get_pos_x() > x:
		move(West)
	while get_pos_y() < y:
		move(North)
	while get_pos_y() > y:
		move(South)

def on_mushroom():
	return get_ground_type() == Grounds.Mushroom

# Every tile down to its first mushroom: the whole layer in sight.
def uncover():
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			go_to(x, y)
			while not on_mushroom():
				dig()
