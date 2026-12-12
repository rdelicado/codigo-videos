# One drawer per type: the type is the number of the drawer.
from mushrooms import uncover, on_mushroom, go_to

# Column 0: six holes, one block deeper than the layer.
def open_drawers():
	for y in range(get_world_size()):
		go_to(0, y)
		while on_mushroom():
			dig()
		dig()

# Ride on the mushroom: west to the corridor, along it to the drawer, and in.
def deliver():
	drawer = measure()
	while get_pos_x() > 1:
		push(West)
		move(West)
	while get_pos_y() < drawer:
		push(North)
		move(North)
	while get_pos_y() > drawer:
		push(South)
		move(South)
	push(West)

# Column 1: the corridor. Only the drawers it has already reached can be used.
def open_corridor():
	for y in range(get_world_size()):
		go_to(1, y)
		while on_mushroom():
			if measure() <= y:
				deliver()
				go_to(1, y)
			else:
				dig()

def empty_the_rest():
	for x in range(2, get_world_size()):
		for y in range(get_world_size()):
			go_to(x, y)
			while on_mushroom():
				deliver()
				go_to(x, y)

def pair_drawers():
	open_drawers()
	open_corridor()
	empty_the_rest()

if __name__ == "__main__":
	clear()
	uncover()
	pair_drawers()
