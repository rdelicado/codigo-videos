# One 5x5 maze per drone for one minute: reused, trying first the ways toward the treasure.
# Side of every maze: 5x5 squares fit 36 times in a 32x32 farm, enough for the 32 drones.
size = 5

# The way back from each direction, and the cell next door in each direction.
opposite = {North: South, South: North, East: West, West: East}
neighbor = {North: (0, 1), South: (0, -1), East: (1, 0), West: (-1, 0)}

# Weird Substance for one 5x5 maze: every maze upgrade doubles the gold and the substance.
def substance():
	level = num_unlocked(Unlocks.Mazes)
	return size * 2 ** (level - 1)

# The maze grows around a bush under the drone.
def create_maze():
	plant(Entities.Bush)
	use_item(Items.Weird_Substance, substance())

# Version 3: the directions that get closer to the treasure first, the others after.
# Distance = steps in x plus steps in y (abs: without sign).
def closer_first(x, y, tx, ty):
	here = abs(tx - x) + abs(ty - y)
	near = []
	far = []
	for d in [North, East, South, West]:
		dx, dy = neighbor[d]
		dist = abs(tx - x - dx) + abs(ty - y - dy)
		if dist < here:
			near.append(d)
		else:
			far.append(d)
	for d in far:
		near.append(d)
	return near

# The same dfs, but it knows where the treasure is and tries the closer directions first.
def dfs(visited, tx, ty):
	if get_entity_type() == Entities.Treasure:
		return True
	x = get_pos_x()
	y = get_pos_y()
	visited.add((x, y))
	for d in closer_first(x, y, tx, ty):
		dx, dy = neighbor[d]
		if (x + dx, y + dy) not in visited and can_move(d):
			move(d)
			if dfs(visited, tx, ty):
				return True
			move(opposite[d])
	return False

# measure() inside a maze gives the position of the treasure.
def find_treasure():
	tx, ty = measure()
	dfs(set(), tx, ty)

# Inside its own square: no wrap around, so plain while loops.
def go_to(x, y):
	while get_pos_x() < x:
		move(East)
	while get_pos_x() > x:
		move(West)
	while get_pos_y() < y:
		move(North)
	while get_pos_y() > y:
		move(South)

# Reuse the maze, as in version 2.
def farm(x, y, stop):
	while get_time() < stop:
		go_to(x, y)
		create_maze()
		reuses = 0
		while reuses < 300 and get_time() < stop:
			find_treasure()
			use_item(Items.Weird_Substance, substance())
			reuses += 1
		find_treasure()
		harvest()

# Centres of the 5x5 squares in zigzag (row after row, every other row backwards),
# so the main drone never walks back through a square that already has a maze.
def centers():
	count = get_world_size() // size
	spots = []
	for row in range(count):
		for i in range(count):
			col = i
			if row % 2 == 1:
				col = count - 1 - i
			spots.append((col * size + size // 2, row * size + size // 2))
	return spots

# A new drone is born on the main drone. 1000 empty turns give the main drone time
# (3 moves) to leave the square before the hedges grow and trap it.
def new_drone(x, y, stop):
	for i in range(1000):
		pass
	farm(x, y, stop)

# One minute (the achievement is gold per minute): a drone on every centre but the last,
# which the main drone keeps; then it waits for all of them.
def run(seconds):
	stop = get_time() + seconds
	spots = centers()
	count = min(len(spots), max_drones())
	drones = []
	for i in range(count - 1):
		x, y = spots[i]
		go_to(x, y)
		drone = spawn_drone(new_drone, x, y, stop)
		drones.append(drone)
	x, y = spots[count - 1]
	go_to(x, y)
	farm(x, y, stop)
	for drone in drones:
		wait_for(drone)

if __name__ == "__main__":
	clear()
	run(60)
