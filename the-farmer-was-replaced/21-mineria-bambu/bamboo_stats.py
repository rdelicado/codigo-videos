# Measures each way of farming bamboo for the same time, from a clean farm.
from bamboo_farm import plant_farm, bamboo_run

def measure_way(name, seconds, fruits, cut):
	clear()
	b = num_items(Items.Bamboo)
	r = num_items(Items.Rice)
	t0 = get_time()
	k0 = get_tick_count()
	plant_farm()
	bamboo_run(seconds, fruits, cut)
	quick_print(name, "bamboo", num_items(Items.Bamboo) - b, "rice", r - num_items(Items.Rice), "s", get_time() - t0, "ticks", get_tick_count() - k0)

# Each way, one minute with the same 24 bamboos.
measure_way("first_fruit", 60, 0, 0)   # cut whole as soon as the first fruit is there
measure_way("replant", 60, 3, 0)       # pluck the 3 fruits, cut whole and replant (1 rice)
measure_way("keep_base", 60, 3, 1)     # pluck the 3 fruits, cut from height 1: the base grows again
