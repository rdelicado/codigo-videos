# Push to a neighbour of the same type; if there is none, dig the mushroom away.
from mushrooms import uncover, on_mushroom

def push_to_match():
	for d in [North, East, South, West]:
		if measure(d) == measure() and can_push(d):
			push(d)
			return True
	return False

def pair_near():
	left = True
	while left:
		left = False
		for x in range(get_world_size()):
			for y in range(get_world_size()):
				if on_mushroom():
					left = True
					if not push_to_match():
						dig()
				move(North)
			move(East)

if __name__ == "__main__":
	clear()
	uncover()
	pair_near()
