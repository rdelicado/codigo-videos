# The same, but walking the path without its loops: same gold, never the same block twice.
from treasure import find_map, follow, shortcut

while True:
	clear()
	path = find_map()
	steps = shortcut(path)        # the path walked in the head first
	gold = num_items(Items.Gold)
	follow(steps)
	quick_print(len(path), "letters,", len(steps), "steps, gold:", num_items(Items.Gold) - gold)
