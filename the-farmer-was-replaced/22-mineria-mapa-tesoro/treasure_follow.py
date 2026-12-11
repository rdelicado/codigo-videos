# Follows the treasure map exactly as it is, letter by letter, one map after another.
from treasure import find_map, follow

while True:
	clear()                       # a fresh underground: a new map
	path = find_map()
	gold = num_items(Items.Gold)
	follow(path)
	quick_print(len(path), "letters,", len(path), "steps, gold:", num_items(Items.Gold) - gold)
