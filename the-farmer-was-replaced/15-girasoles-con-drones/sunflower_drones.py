# Sunflowers with one drone per column (32x32 farm, 32 drones) keeping the x8 power bonus.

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

# One drone plants its column and writes down where each petal number is: {petals: [rows]}.
# measure() already works before the sunflower is grown. The dictionary goes back to the first drone.
def plant_column(x):
	go_to_column(x)
	flowers = {}
	for _ in range(get_world_size()):
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Sunflower)
		if get_water() < 0.75:
			use_item(Items.Water)
		petals = measure()
		if petals not in flowers:
			flowers[petals] = []
		flowers[petals].append(get_pos_y())
		move(North)
	return flowers

# Harvests the given rows of column x, waiting for each flower to be grown.
# Harvesting too early destroys the plant and gives nothing.
def harvest_rows(x, rows):
	go_to_column(x)
	for y in rows:
		go_to_row(y)
		while not can_harvest():
			pass
		harvest()

# One drone per column; the first drone plants column 0 itself.
# Waiting in the order they were spawned keeps columns[x] = dictionary of column x.
def plant_farm():
	drones = []
	for x in range(1, get_world_size()):
		drones.append(spawn_drone(plant_column, x))
	columns = [plant_column(0)]
	for drone in drones:
		columns.append(wait_for(drone))
	return columns

# Every flower with this number of petals, in the whole farm.
# Only columns that have some get a drone. The final wait_for calls are the barrier: nobody moves on
# to the next number while a flower with more petals is still standing.
def harvest_petals(columns, petals):
	drones = []
	for x in range(1, get_world_size()):
		if petals in columns[x]:
			rows = columns[x][petals]
			drone = spawn_drone(harvest_rows, x, rows)
			drones.append(drone)
	if petals in columns[0]:
		harvest_rows(0, columns[0][petals])
	for drone in drones:
		wait_for(drone)

# Plant, then harvest from 15 petals down to 7 (range stops before 6).
# Only the last 9 flowers miss the x8 bonus: fewer than 10 are left.
def main():
	columns = plant_farm()
	for petals in range(15, 6, -1):
		harvest_petals(columns, petals)

# Runs only when you press play on this file, not when sunflower_stats imports it.
if __name__ == "__main__":
	clear()
	while True:
		main()
