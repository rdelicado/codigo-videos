# Fastest reset: from one tile of grass to the leaderboard.

# The shopping list, in order. A name repeated is the next level.
plan = [
	Unlocks.Speed, Unlocks.Plant, Unlocks.Expand, Unlocks.Speed,
	Unlocks.Expand, Unlocks.Watering, Unlocks.Carrots, Unlocks.Speed,
	Unlocks.Expand, Unlocks.Grass, Unlocks.Trees, Unlocks.Grass,
	Unlocks.Carrots, Unlocks.Expand, Unlocks.Speed, Unlocks.Speed,
	Unlocks.Trees, Unlocks.Sunflowers, Unlocks.Pumpkins, Unlocks.Trees,
	Unlocks.Carrots, Unlocks.Grass, Unlocks.Expand, Unlocks.Pumpkins,
	Unlocks.Watering, Unlocks.Trees, Unlocks.Carrots, Unlocks.Pumpkins,
	Unlocks.Fertilizer, Unlocks.Cactus, Unlocks.Expand, Unlocks.Fertilizer,
	Unlocks.Trees, Unlocks.Grass, Unlocks.Carrots, Unlocks.Pumpkins,
	Unlocks.Mazes, Unlocks.Megafarm, Unlocks.Megafarm, Unlocks.Fertilizer,
	Unlocks.Cactus, Unlocks.Dinosaurs, Unlocks.Pumpkins, Unlocks.Expand,
	Unlocks.Megafarm, Unlocks.Mazes, Unlocks.Cactus, Unlocks.Mazes,
	Unlocks.Dinosaurs, Unlocks.Dinosaurs, Unlocks.Mazes, Unlocks.Dinosaurs,
	# Added after measuring: they cost little and cut the last part in half.
	Unlocks.Fertilizer, Unlocks.Trees, Unlocks.Trees, Unlocks.Mazes,
	Unlocks.Leaderboard
]

# A dictionary so that functions can change it without the global keyword.
state = {"powering": False}

# Works on any farm size, from one tile up.
def width():
	# The first expansion is a single column.
	if num_unlocked(Unlocks.Expand) == 1:
		return 1
	return get_world_size()

def all_cells():
	cells = []
	for x in range(width()):
		for y in range(get_world_size()):
			cells.append((x, y))
	return cells

# Goes to a cell the short way, wrapping around the edge when that is closer.
def go_to(cell):
	tx, ty = cell
	n = get_world_size()
	if width() > 1:
		east = (tx - get_pos_x() + n) % n
		if east <= n // 2:
			for _ in range(east):
				move(East)
		else:
			for _ in range(n - east):
				move(West)
	north = (ty - get_pos_y() + n) % n
	if north <= n // 2:
		for _ in range(north):
			move(North)
	else:
		for _ in range(n - north):
			move(South)

# Cuts a list into one part for each drone.
def split(things):
	count = min(max_drones(), len(things))
	parts = []
	for k in range(count):
		part = []
		for i in range(k * len(things) // count, (k + 1) * len(things) // count):
			part.append(things[i])
		parts.append(part)
	return parts

# Every part goes to its own drone; waits for all of them.
def run_all(task, parts):
	drones = []
	results = []
	for k in range(1, len(parts)):
		drone = spawn_drone(task, parts[k])
		if drone == None:
			results.append(task(parts[k]))
		else:
			drones.append(drone)
	results.append(task(parts[0]))
	for drone in drones:
		results.append(wait_for(drone))
	return results

def water():
	# Watering costs an action: it only pays off while the farm is small.
	if get_world_size() < 6 and num_unlocked(Unlocks.Watering) > 0:
		if get_water() < 0.5 and num_items(Items.Water) >= num_drones():
			use_item(Items.Water)

# Carrots, pumpkins, cactus and sunflowers only grow on soil.
def need_soil():
	if get_ground_type() != Grounds.Soil:
		till()

# Leaves the right plant growing on this tile, harvesting what is ready.
def tend(crop):
	if get_entity_type() == crop:
		if not can_harvest():
			water()
			return
		harvest()
	elif get_entity_type() != None:
		if can_harvest() or get_entity_type() != Entities.Grass:
			harvest()
	if crop == Entities.Carrot:
		need_soil()
	elif crop == Entities.Grass:
		if get_ground_type() == Grounds.Soil:
			till()
	if get_entity_type() != crop:
		plant(crop)
	water()

# Trees grow slower next to each other, so they alternate with bushes.
def wood_plant():
	if num_unlocked(Unlocks.Trees) > 0 and (get_pos_x() + get_pos_y()) % 2 == 0:
		return Entities.Tree
	return Entities.Bush

# One job per crop: what each drone does with its own cells.
def hay_part(cells):
	for cell in cells:
		go_to(cell)
		tend(Entities.Grass)

def wood_part(cells):
	for cell in cells:
		go_to(cell)
		tend(wood_plant())

def carrot_part(cells):
	for cell in cells:
		go_to(cell)
		tend(Entities.Carrot)

# Fertilized plants get infected: half of their harvest is Weird Substance.
def weird_part(cells):
	for cell in cells:
		go_to(cell)
		tend(wood_plant())
		if not can_harvest() and num_items(Items.Fertilizer) >= num_drones():
			use_item(Items.Fertilizer)

# One giant pumpkin: each drone plants its part and stays until all are grown.
def pumpkin_part(cells):
	for cell in cells:
		go_to(cell)
		if get_entity_type() != None and get_entity_type() != Entities.Pumpkin:
			harvest()
		need_soil()
		plant(Entities.Pumpkin)
		water()
	pending = cells
	while len(pending) > 0:
		still = []
		for cell in pending:
			go_to(cell)
			if not can_harvest():
				plant(Entities.Pumpkin)
				water()
				still.append(cell)
		pending = still

# Insertion sort: moves the new cactus back until it is in order.
def sort_here(i, forward, back):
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

def cactus_columns(columns):
	for x in columns:
		go_to((x, 0))
		for i in range(get_world_size()):
			if get_entity_type() != Entities.Cactus:
				if get_entity_type() != None:
					harvest()
				need_soil()
				plant(Entities.Cactus)
			sort_here(i, North, South)
			if i < get_world_size() - 1:
				move(North)

def cactus_rows(rows):
	for y in rows:
		go_to((0, y))
		for i in range(get_world_size()):
			sort_here(i, East, West)
			if i < get_world_size() - 1:
				move(East)

# All columns first, then all rows, and one harvest for the whole farm.
def cactus_field():
	lines = []
	for i in range(get_world_size()):
		lines.append(i)
	run_all(cactus_columns, split(lines))
	run_all(cactus_rows, split(lines))
	go_to((0, 0))
	while not can_harvest():
		pass
	harvest()

# Plants sunflowers and remembers where each number of petals is.
def sunflower_part(cells):
	flowers = {}
	for cell in cells:
		go_to(cell)
		if get_entity_type() != Entities.Sunflower:
			if get_entity_type() != None:
				harvest()
			need_soil()
			plant(Entities.Sunflower)
			water()
		petals = measure()
		if petals not in flowers:
			flowers[petals] = []
		flowers[petals].append(cell)
	return flowers

def pick_part(cells):
	for cell in cells:
		go_to(cell)
		while not can_harvest():
			pass
		harvest()

# Most petals first: every harvest gets the bonus.
def sunflower_field():
	found = run_all(sunflower_part, split(all_cells()))
	for petals in range(15, 6, -1):
		cells = []
		for flowers in found:
			if petals in flowers:
				for cell in flowers[petals]:
					cells.append(cell)
		if len(cells) > 0:
			run_all(pick_part, split(cells))

opposite = {North: South, South: North, East: West, West: East}

def in_maze():
	entity = get_entity_type()
	return entity == Entities.Hedge or entity == Entities.Treasure

# One new drone for every extra way; without free drones, this one tries them.
# Maze search (video 13).
def explore(back):
	if not in_maze():
		return False
	if get_entity_type() == Entities.Treasure:
		harvest()
		return True
	ways = []
	for d in [North, East, South, West]:
		if d != back and can_move(d):
			ways.append(d)
	mine = []
	for i in range(len(ways)):
		d = ways[i]
		if i == len(ways) - 1 or max_drones() == 1:
			mine.append(d)
		elif not spawn_drone(go, d):
			mine.append(d)
	for d in mine:
		move(d)
		if explore(opposite[d]):
			return True
		if not in_maze():
			return False
		move(opposite[d])
	return False

def go(d):
	move(d)
	return explore(opposite[d])

# One maze as big as the farm: it gives the most gold per Weird Substance.
def maze():
	size = get_world_size() * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
	if num_items(Items.Weird_Substance) < size:
		farm(Items.Weird_Substance, size * 10)
	if get_entity_type() != None:
		harvest()
	plant(Entities.Bush)
	use_item(Items.Weird_Substance, size)
	explore(None)
	while num_drones() > 1:
		pass

neighbor = {North: (0, 1), South: (0, -1), East: (1, 0), West: (-1, 0)}

# A loop that visits every tile once (the farm side must be even).
def cycle_path(n):
	path = []
	for i in range(n - 1):
		path.append(North)
	for i in range(n - 1):
		path.append(East)
	for i in range((n - 2) // 2):
		path.append(South)
		for j in range(n - 2):
			path.append(West)
		path.append(South)
		for j in range(n - 2):
			path.append(East)
	path.append(South)
	for i in range(n - 1):
		path.append(West)
	return path

# The snake: shortcuts while it is short, then the full loop until it fills the farm.
def snake():
	stock(Entities.Apple, get_world_size() ** 2)
	clear()
	size = get_world_size() ** 2
	path = cycle_path(get_world_size())
	place = {}
	x = 0
	y = 0
	for i in range(size):
		place[(x, y)] = i
		dx, dy = neighbor[path[i]]
		x += dx
		y += dy
	change_hat(Hats.Dinosaur_Hat)
	head = 0
	apple = 0
	body = [0]
	tail = 0
	alive = True
	while alive and len(body) - tail < size // 3:
		eating = head == apple
		if eating:
			apple = place[measure()]
		to_apple = (apple - head) % size
		to_tail = (body[tail] - head) % size
		if to_tail == 0:
			to_tail = size
		best = path[head]
		jump = 1
		x = get_pos_x()
		y = get_pos_y()
		for d in neighbor:
			dx, dy = neighbor[d]
			spot = (x + dx, y + dy)
			if spot in place:
				p = (place[spot] - head) % size
				if p > jump and p <= to_apple and p < to_tail - 1:
					jump = p
					best = d
		alive = move(best)
		head = (head + jump) % size
		body.append(head)
		if not eating:
			tail += 1
	while move(path[head]):
		head = (head + 1) % size
	change_hat(Hats.Straw_Hat)

# Gets the items needed to plant something on that many tiles.
def stock(entity, tiles):
	cost = get_cost(entity)
	for item in cost:
		if num_items(item) < cost[item] * tiles:
			farm(item, cost[item] * tiles * 3)

# One round of whatever produces this item.
def one_round(item):
	if item == Items.Hay:
		run_all(hay_part, split(all_cells()))
	elif item == Items.Wood:
		run_all(wood_part, split(all_cells()))
	elif item == Items.Carrot:
		stock(Entities.Carrot, len(all_cells()))
		run_all(carrot_part, split(all_cells()))
	elif item == Items.Pumpkin:
		stock(Entities.Pumpkin, len(all_cells()) * 2)
		run_all(pumpkin_part, split(all_cells()))
		harvest()
	elif item == Items.Cactus:
		stock(Entities.Cactus, len(all_cells()))
		cactus_field()
	elif item == Items.Power:
		stock(Entities.Sunflower, len(all_cells()))
		sunflower_field()
	elif item == Items.Weird_Substance:
		run_all(weird_part, split(all_cells()))
	elif item == Items.Gold:
		maze()
	elif item == Items.Bone:
		snake()

# Power makes every drone twice as fast.
def keep_power():
	if state["powering"] or num_unlocked(Unlocks.Sunflowers) == 0:
		return
	if num_items(Items.Power) < 100:
		state["powering"] = True
		while num_items(Items.Power) < 500:
			one_round(Items.Power)
		state["powering"] = False

# Rounds of one item until there is enough of it.
def farm(item, goal):
	while num_items(item) < goal:
		keep_power()
		one_round(item)

# True only if every item of the price is already there.
def can_pay(cost):
	for item in cost:
		if num_items(item) < cost[item]:
			return False
	return True

# Farming one item can spend another one, so check again until all are there.
def buy(upgrade):
	cost = get_cost(upgrade)
	while not can_pay(cost):
		for item in cost:
			farm(item, cost[item])
	unlock(upgrade)
	quick_print(get_time(), upgrade, num_unlocked(upgrade), cost)

if __name__ == "__main__":
	for upgrade in plan:
		buy(upgrade)
