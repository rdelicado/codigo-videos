# Magnet, but first down to the rock without asking: iron only lives in the rock, so it looks like the
# questions asked in the 32 blocks of dirt above it are coal thrown away. Measured in the game (2 rounds each):
# it spends half the coal, but it also mines half the iron, so it costs about the same coal per iron
# (4.7 against 5.1). The magnet already gives directions from 8 blocks down, before the rock.
from iron_vein import mine_vein, below_rock

def magnet_round():
	clear()
	# The only new lines: dig through the 32 blocks of dirt (down to z -32, where the rock starts) without asking.
	while get_pos_z() > -32:
		dig()
	# From here on, the same as iron_magnet.py.
	while num_items(Items.Coal) > 0:
		d = prospect_iron()
		if d != None:
			move(d)
		elif get_ground_type() == Grounds.Iron:
			mine_vein()
		elif below_rock():
			return
		else:
			dig()

if __name__ == "__main__":
	while num_items(Items.Coal) > 0:
		magnet_round()
