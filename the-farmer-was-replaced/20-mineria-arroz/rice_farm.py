# Rice: the clay sheet is a few blocks thick, so after each harvest the dry terrace is dug away
# and new rice is planted in the clay right below it. Only when the sheet is used up, clear().

# Goes down every column to the clay with while (we do not know how many blocks of dirt there are)
# and plants the first rice. The farm is walked with for: we know how many tiles it has.
def plant_farm():
	n = get_world_size()
	for x in range(n):
		for y in range(n):
			while get_ground_type() != Grounds.Clay:
				dig()
			plant(Entities.Rice)
			move(North)
		move(East)

# One visit to a tile. Each state of the ground asks for something different, and one leads to the next:
# grown rice -> harvest; dry terrace -> dig it away; clay -> plant. Returns False when the sheet is used up here.
def tend():
	if can_harvest():
		harvest()
	if get_ground_type() == Grounds.Dry_Rice_Terrace:
		dig()
	if get_ground_type() == Grounds.Clay:
		plant(Entities.Rice)
	return get_ground_type() == Grounds.Rice_Terrace

# One round: a new underground, the whole farm planted, then sweeps until no tile has clay left.
def rice_round():
	clear()
	plant_farm()
	n = get_world_size()
	left = n * n
	while left > 0:
		left = 0
		for x in range(n):
			for y in range(n):
				if tend():
					left = left + 1
				move(North)
			move(East)

if __name__ == "__main__":
	while True:
		rice_round()
