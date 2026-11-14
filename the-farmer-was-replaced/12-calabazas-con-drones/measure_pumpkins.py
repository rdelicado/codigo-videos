# Measures pumpkin_drones: seconds and pumpkins of each giant pumpkin, and pumpkins per minute.
import pumpkin_drones

rounds = 5
size = 0	# 0 = the whole farm
one_too = True	# also measure a single drone doing the whole farm

# The same job with one drone: the whole farm is a single chunk.
def one_drone():
	n = get_world_size()
	pumpkin_drones.grow_chunk(0, n * n)
	harvest()

def measure(name, program):
	first = num_items(Items.Pumpkin)
	start = get_time()
	for i in range(rounds):
		before = num_items(Items.Pumpkin)
		t0 = get_time()
		program()
		quick_print(name, i + 1,
			"| farm:", get_world_size(),
			"| drones:", max_drones(),
			"| pumpkins:", num_items(Items.Pumpkin) - before,
			"| s:", get_time() - t0)
	total = num_items(Items.Pumpkin) - first
	quick_print(name, "total:", total, "| s:", get_time() - start,
		"| per minute:", total * 60 / (get_time() - start))

if size >= 3:
	set_world_size(size)
clear()
if one_too:
	measure("one", one_drone)
measure("drones", pumpkin_drones.giant_pumpkin)
