# The exact block of the closest quartz from three distances: one step east, one step north and Pythagoras.
opposite = {North: South, East: West, South: North, West: East}

# The closest whole number.
def whole(n):
	return (n + 0.5) // 1

# One step took the distance from a to b: how many steps away was the quartz?
def steps_away(a, b):
	return whole((a**2 - b**2 + 1) / 2)

# A step out of the hole climbs: dig back down to the same height.
def step(direction, z):
	move(direction)
	while get_pos_z() > z:
		dig()

# Down to the rock, and deeper until the rod answers.
def first_distance():
	while get_ground_type() != Grounds.Rock:
		dig()
	a = prospect_quartz()
	while a == None:
		dig()
		a = prospect_quartz()
	return a

def find_quartz():
	a = first_distance()
	z = get_pos_z()
	step(East, z)
	b = prospect_quartz()
	step(North, z)
	c = prospect_quartz()
	x = steps_away(a, b)
	y = steps_away(b, c)
	depth = whole((a**2 - x**2 - y**2)**0.5)
	return (x, y, z - depth)

def go_to(x, y):
	while get_pos_x() < x:
		move(East)
	while get_pos_x() > x:
		move(West)
	while get_pos_y() < y:
		move(North)
	while get_pos_y() > y:
		move(South)

def dig_to(z):
	while get_pos_z() > z:
		dig()

# The same vein function as iron, looking for quartz.
def mine_vein():
	if get_ground_type() == Grounds.Quartz:
		dig()
		mine_vein()
	for d in [North, East, South, West]:
		if get_ground_type(d) == Grounds.Quartz:
			move(d)
			mine_vein()
			move(opposite[d])
