# Minesweeper: all or nothing, first with one number and then with two.
from dynamite import go_to, uncover, around, farm

numbers = {}	# open tile -> live blocks around it
live = set()	# tiles that are live for sure

# Returns True when the layer is finished: solved or blown up.
def open_tile(tile):
	go_to(tile)
	dig()
	if get_ground_type() != Grounds.Soot or measure() == None:
		return True
	numbers[tile] = measure()
	return False

# The hidden tiles around a number, and how many of them are live.
def get_clue(tile):
	hidden = set()
	count = numbers[tile]
	for other in around(tile):
		if other in live:
			count -= 1
		elif other not in numbers:
			hidden.add(other)
	return (hidden, count)

# All or nothing: no live blocks, or every tile is live.
def settle(hidden, count, safe):
	if count == 0:
		for tile in hidden:
			safe.add(tile)
	elif count == len(hidden):
		for tile in hidden:
			live.add(tile)

# One clue inside another: the difference is a new clue.
def compare(clues, safe):
	for small in clues:
		for big in clues:
			rest = set()
			for tile in big[0]:
				if tile not in small[0]:
					rest.add(tile)
			if len(rest) == len(big[0]) - len(small[0]):
				settle(rest, big[1] - small[1], safe)

def guess():
	for tile in farm:
		if tile not in numbers and tile not in live:
			return tile

def sweep():
	while True:
		known = len(live)
		safe = set()
		clues = []
		for tile in numbers:
			clue = get_clue(tile)
			settle(clue[0], clue[1], safe)
			clues.append(clue)
		if len(safe) == 0 and len(live) == known:
			compare(clues, safe)
		if len(safe) == 0 and len(live) == known:
			safe.add(guess())
		for tile in safe:
			if open_tile(tile):
				return

if __name__ == "__main__":
	clear()
	uncover()
	sweep()
