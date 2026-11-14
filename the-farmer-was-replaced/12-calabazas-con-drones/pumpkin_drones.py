# Giant pumpkin with every drone, for any farm and any number of drones.

# Goes to a cell the short way, wrapping around the edge when that is closer.
def go_to(target):
	tx, ty = target
	n = get_world_size()
	west = (get_pos_x() - tx + n) % n
	south = (get_pos_y() - ty + n) % n
	if west <= n // 2:
		for _ in range(west):
			move(West)
	else:
		for _ in range(n - west):
			move(East)
	if south <= n // 2:
		for _ in range(south):
			move(South)
	else:
		for _ in range(n - south):
			move(North)

# Plants the cells start..end of the ribbon (column after column) and returns them:
# every one is still pending until it has been seen fully grown.
def plant_chunk(start, end):
	n = get_world_size()
	pending = []
	go_to((start // n, start % n))
	for i in range(start, end):
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Pumpkin)
		if get_water() < 0.75:
			use_item(Items.Water)
		pending.append((i // n, i % n))
		move(North)
		if i % n == n - 1:
			move(East)
	return pending

# Goes back only to the pending cells, again and again, until none is left.
def check_chunk(pending):
	while len(pending) > 0:
		still = []
		for cell in pending:
			go_to(cell)
			if not can_harvest():
				plant(Entities.Pumpkin)
				still.append(cell)
		pending = still

# The whole job of one drone: plant its chunk and stay until every pumpkin is grown.
def grow_chunk(start, end):
	check_chunk(plant_chunk(start, end))

# Splits the farm between all the drones and waits for every one of them.
def in_parallel(task):
	n = get_world_size()
	total = n * n
	chunks = min(max_drones(), total)
	drones = []
	for k in range(1, chunks):
		start = k * total // chunks
		end = (k + 1) * total // chunks
		drone = spawn_drone(task, start, end)
		if drone == None:
			task(start, end)
		else:
			drones.append(drone)
	task(0, total // chunks)
	for drone in drones:
		wait_for(drone)

# One giant pumpkin: nobody harvests until every drone has finished its chunk.
def giant_pumpkin():
	in_parallel(grow_chunk)
	harvest()

if __name__ == "__main__":
	clear()
	while True:
		giant_pumpkin()
