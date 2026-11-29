# The program of video 16, unchanged: cactus_race imports it.

# Cactus with one drone per column and then per row (32x32 farm, 32 drones).
# One harvest takes all 1024 cactus: 33,554,432 with the upgrades of this save, about 54 s per field.

# Shortest way to column x: the farm wraps around, so sometimes going West is shorter.
def go_to_column(x):
	n = get_world_size()
	east = (x - get_pos_x() + n) % n
	if east <= n // 2:
		for _ in range(east):
			move(East)
	else:
		for _ in range(n - east):
			move(West)

# The same for the row: shortest way to row y, wrapping around the edge.
def go_to_row(y):
	n = get_world_size()
	north = (y - get_pos_y() + n) % n
	if north <= n // 2:
		for _ in range(north):
			move(North)
	else:
		for _ in range(n - north):
			move(South)

# Insertion sort on one line of cactus (a column or a row): walk forward, take the new cactus
# back while the one behind is bigger, and walk forward again. j > 0 stops it from swapping
# across the edge of the farm. The last move wraps around to the start of the line.
def sort_line(forward, back):
	for i in range(1, get_world_size()):
		move(forward)
		j = i
		while j > 0:
			if measure(back) > measure():
				swap(back)
				move(back)
				j -= 1
			else:
				break
		for _ in range(i - j):
			move(forward)
	move(forward)

# Phase 1, one drone per column: plant the whole column and sort it northwards.
def column(x):
	go_to_column(x)
	go_to_row(0)
	for _ in range(get_world_size()):
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Cactus)
		move(North)
	sort_line(North, South)

# Phase 2, one drone per row: the cactus are already there, only sort the row eastwards.
# Sorting the rows keeps the columns sorted.
def row(y):
	go_to_row(y)
	go_to_column(0)
	sort_line(East, West)

# The barrier: one drone per line (the first drone does line 0) and wait for all of them.
def in_parallel(task):
	drones = []
	for i in range(1, get_world_size()):
		drones.append(spawn_drone(task, i))
	task(0)
	for drone in drones:
		wait_for(drone)

# All columns, then all rows, then one harvest takes the whole sorted field.
def main():
	in_parallel(column)
	in_parallel(row)
	while not can_harvest():
		pass
	harvest()

if __name__ == "__main__":
	clear()
	while True:
		main()
