# Bamboo grows 1 block per second and stops at each of its 3 fruits until the drone plucks it.
# The yield is the square of the pieces cut, so letting it grow tall pays.
# The drone can't fly down onto a bamboo, so it works from two empty lanes (columns 0 and 3).

opposite = {East: West, West: East, North: South, South: North}
lanes = [0, 3]
sides = [East, West]
ready = {}      # (x, y) of each bamboo -> second when its next fruit is there
plucked = {}    # (x, y) of each bamboo -> fruits plucked since it started growing

def next_to(d):
	n = get_world_size()
	if d == East:
		return ((get_pos_x() + 1) % n, get_pos_y())
	return ((get_pos_x() - 1) % n, get_pos_y())

# Column by column, up one and down the next, so the drone never flies into a bamboo it has planted.
def plant_farm():
	n = get_world_size()
	d = North
	for x in range(n):
		for y in range(n):
			if x % 3 != 0:
				till()
				plant(Entities.Bamboo)
				ready[(x, y)] = get_time() + measure() + 1.5
				plucked[(x, y)] = 0
			if y < n - 1:
				move(d)
		d = opposite[d]
		move(East)

# One bamboo, seen from the lane. fruits = how many fruits to pluck before cutting;
# cut = height of the cut (0 takes the whole plant and replants, 1 keeps the base and it grows again).
def tend(d, fruits, cut):
	pos = next_to(d)
	if get_time() < ready[pos]:
		return
	h = measure(d)
	if plucked[pos] < fruits:
		hover(h)
		move(d)
		move(opposite[d])
		plucked[pos] = plucked[pos] + 1
		ready[pos] = get_time() + measure(d) - h + 0.5
	else:
		hover(cut)
		move(d)
		if cut == 0:
			plant(Entities.Bamboo)
			ready[pos] = get_time() + measure() + 1.5
		move(opposite[d])
		if cut == 1:
			ready[pos] = get_time() + measure(d) + 0.5
		plucked[pos] = 0

# Flies high over the bamboo to the lane and comes down.
def go_to_lane(x):
	hover(18)
	while get_pos_x() != x:
		move(East)
	hover(1)

def bamboo_run(seconds, fruits, cut):
	n = get_world_size()
	t0 = get_time()
	while get_time() - t0 < seconds:
		for lane in lanes:
			go_to_lane(lane)
			for y in range(n):
				for d in sides:
					tend(d, fruits, cut)
				move(North)

if __name__ == "__main__":
	clear()
	plant_farm()
	bamboo_run(600, 3, 1)
