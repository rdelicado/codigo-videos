# The same minesweeper without comparing clues: when one number is not enough, it guesses.
from dynamite import uncover
from sweeper import numbers, live, open_tile, get_clue, settle, guess

def sweep_two_rules():
	while True:
		known = len(live)
		safe = set()
		for tile in numbers:
			clue = get_clue(tile)
			settle(clue[0], clue[1], safe)
		if len(safe) == 0 and len(live) == known:
			safe.add(guess())
		for tile in safe:
			if open_tile(tile):
				return

if __name__ == "__main__":
	clear()
	uncover()
	sweep_two_rules()
