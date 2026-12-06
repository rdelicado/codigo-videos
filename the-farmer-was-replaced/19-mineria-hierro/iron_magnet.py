# Magnet: prospect_iron() points one step towards the closest iron. One coal per call.
# The distance counts the steps over the farm AND the blocks to dig.
from iron_vein import mine_vein, below_rock

def magnet_round():
	# A new underground to start from.
	clear()
	# while, not for: we do not know how many questions we will need.
	# Checking the coal here means the third meaning of None (no coal) never happens.
	while num_items(Items.Coal) > 0:
		# Ask once and keep the answer: asking again to move would cost another coal.
		d = prospect_iron()
		if d != None:
			move(d)
		# None means: right above the iron, or no iron in range (we already checked the coal).
		elif get_ground_type() == Grounds.Iron:
			mine_vein()
		elif below_rock():
			return
		# Above the iron or out of range: digging one block also brings us closer. Ask again.
		else:
			dig()

if __name__ == "__main__":
	while num_items(Items.Coal) > 0:
		magnet_round()
