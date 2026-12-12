# Digging in order, without looking at the numbers.
from dynamite import all_tiles, uncover
from sweeper import open_tile

def dig_blind():
	for tile in all_tiles():
		if open_tile(tile):
			return

if __name__ == "__main__":
	clear()
	uncover()
	dig_blind()
