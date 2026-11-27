# For comparison only: no drone waits for the others.

def go_to_column(x):
	n = get_world_size()
	east = (x - get_pos_x() + n) % n
	if east <= n // 2:
		for _ in range(east):
			move(East)
	else:
		for _ in range(n - east):
			move(West)

def go_to_row(y):
	n = get_world_size()
	north = (y - get_pos_y() + n) % n
	if north <= n // 2:
		for _ in range(north):
			move(North)
	else:
		for _ in range(n - north):
			move(South)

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

def harvest_rows(x, rows):
	go_to_column(x)
	for y in rows:
		go_to_row(y)
		while not can_harvest():
			pass
		harvest()

# The version that fails: each drone harvests its own column from 15 to 7 without waiting for the others,
# so it usually picks a flower while another column still has one with more petals.
def work(x):
	flowers = plant_column(x)
	for petals in range(15, 6, -1):
		if petals in flowers:
			harvest_rows(x, flowers[petals])

def main():
	drones = []
	for x in range(1, get_world_size()):
		drones.append(spawn_drone(work, x))
	work(0)
	for drone in drones:
		wait_for(drone)

if __name__ == "__main__":
	clear()
	while True:
		main()
