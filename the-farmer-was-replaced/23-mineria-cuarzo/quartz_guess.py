# Hot or cold: walk while the distance shrinks.
from quartz import first_distance, step, opposite, mine_vein

def walk(direction, z, best):
	while True:
		step(direction, z)
		d = prospect_quartz()
		if d == None or d > best:
			move(opposite[direction])
			return best
		best = d

def guess_quartz():
	best = first_distance()
	z = get_pos_z()
	best = walk(East, z, best)
	best = walk(North, z, best)
	while get_ground_type() != Grounds.Quartz:
		dig()

if __name__ == "__main__":
	while num_items(Items.Iron) > 0:
		clear()
		guess_quartz()
		mine_vein()
