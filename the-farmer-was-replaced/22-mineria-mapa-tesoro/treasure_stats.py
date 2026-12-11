# Measures both ways map by map: following the map as it is and without its loops.
from treasure import find_map, follow, shortcut

if num_unlocked(Unlocks.Treasure_Map) == 0:
	quick_print("cost", get_cost(Unlocks.Treasure_Map), "bought", unlock(Unlocks.Treasure_Map))

def one_map(name, cut):
	clear()
	t0 = get_time()
	path = find_map()
	t1 = get_time()
	todo = path
	if cut:
		todo = shortcut(path)
	g = num_items(Items.Gold)
	follow(todo)
	t2 = get_time()
	quick_print(name, "letters", len(path), "walked", len(todo), "gold", num_items(Items.Gold) - g, "search_s", t1 - t0, "follow_s", t2 - t1)
	quick_print("path", path)
	quick_print("kept", todo)

for r in range(2):
	one_map("follow", False)
	one_map("shortcut", True)
