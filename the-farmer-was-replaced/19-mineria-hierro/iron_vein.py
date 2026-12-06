# The underground: where the rock is over, and how to take a whole vein of iron.
# Imported by iron_blind, iron_magnet and iron_magnet_rock: the file name matters.

# The opposite of each direction: to come back after following a branch of the vein.
opposite = {North: South, East: West, South: North, West: East}

# Mines the whole vein from here. Same idea as in the coal video, but iron veins also go DOWN:
# after digging the block below, it calls itself from there, so it looks below and around again.
# Iron blocks always touch by a side (never only by a corner), so looking at 4 sides is enough.
def mine_vein():
	if get_ground_type() == Grounds.Iron:
		dig()
		mine_vein()
	for d in [North, East, South, West]:
		if get_ground_type(d) == Grounds.Iron:
			move(d)
			mine_vein()
			move(opposite[d])

# Under the farm there are 32 blocks of dirt (z 0 to -31), then 32 of rock (z -32 to -63), then dirt again.
# Iron only lives in the rock, so dirt deeper than -32 means there is nothing more to find in this column.
def below_rock():
	return get_ground_type() == Grounds.Dirt and get_pos_z() < -32
