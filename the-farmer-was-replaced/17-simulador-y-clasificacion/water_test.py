# Does watering help? Carrots on a size x size farm with one drone, until reaching `goal` carrots.
# Run it only through compare_water: size, water_level and goal arrive from simulate().

# Work of one tile.
def visit():
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
	# With water_level 0 this is never true: no watering.
	if get_water() < water_level:
		use_item(Items.Water)

set_world_size(size)
# The program must end, or simulate() never returns the time.
while num_items(Items.Carrot) < goal:
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			visit()
			move(North)
		move(East)
