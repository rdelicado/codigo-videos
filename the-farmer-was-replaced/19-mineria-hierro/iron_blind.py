# Blind: a shaft in every tile of the farm, hoping to hit iron.
# A shaft only sees what is right below it: a vein one tile away goes unnoticed.
from iron_vein import mine_vein, below_rock

# Digs down until it finds iron (True) or reaches the hard dirt under the rock (False: give up).
def dig_to_iron():
	while get_ground_type() != Grounds.Iron:
		if below_rock():
			return False
		dig()
	return True

# One round: a new underground (clear), then one shaft per tile, column by column.
def blind_round():
	clear()
	n = get_world_size()
	for x in range(n):
		for y in range(n):
			if dig_to_iron():
				mine_vein()
			move(North)
		move(East)

# Runs forever: stop it with Shift+F5.
if __name__ == "__main__":
	while True:
		blind_round()
