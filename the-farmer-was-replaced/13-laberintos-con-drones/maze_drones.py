# Finds the treasure of a maze with several drones: at every fork, one drone per path.
# A new maze has no loops, so the paths never meet again and no drone walks another's corridor.

# The way back from each direction.
opposite = {
	North: South,
	South: North,
	East: West,
	West: East
}

# A maze over the whole farm, from a bush under the drone.
def create_maze():
	plant(Entities.Bush)
	level = num_unlocked(Unlocks.Mazes)
	substance = get_world_size() * 2 ** (level - 1)
	use_item(Items.Weird_Substance, substance)

# While the maze exists there is a hedge or the treasure under the drone.
# Once someone harvests the treasure the maze is gone: every drone stops.
def in_maze():
	entity = get_entity_type()
	if entity == Entities.Hedge:
		return True
	return entity == Entities.Treasure

# What every drone does. back = the direction it came from, so it never turns around.
def explore(back):
	if not in_maze():
		return False
	if get_entity_type() == Entities.Treasure:
		harvest()
		return True
	# the paths from here: any direction but back, without a hedge
	ways = []
	for d in [North, East, South, West]:
		if d != back and can_move(d):
			ways.append(d)
	# the last path is mine; for the others, a new drone.
	# With no free drone, spawn_drone returns None and that path is mine too.
	mine = []
	for i in range(len(ways)):
		d = ways[i]
		last = i == len(ways) - 1
		if last or not spawn_drone(go, d):
			mine.append(d)
	# my paths one by one, like dfs
	for d in mine:
		move(d)
		if explore(opposite[d]):
			return True
		if not in_maze():
			return False
		move(opposite[d])
	return False

# A new drone is born on the fork: one step into its path, then it explores.
def go(d):
	move(d)
	return explore(opposite[d])

if __name__ == "__main__":
	clear()
	create_maze()
	explore(None)
