# One vein in a simulated farm; way comes from the launcher ("math" or "guess").
from quartz import find_quartz, go_to, dig_to, mine_vein
from quartz_guess import guess_quartz

clear()
t0 = get_time()
i0 = num_items(Items.Iron)
if way == "math":
	place = find_quartz()
	go_to(place[0], place[1])
	dig_to(place[2])
else:
	place = None
	guess_quartz()
t1 = get_time()
i1 = num_items(Items.Iron)
spot = (get_pos_x(), get_pos_y(), get_pos_z(), get_ground_type())
mine_vein()
quick_print(way, "iron", i0 - i1, "find_s", t1 - t0, "vein_s", get_time() - t1, "quartz", num_items(Items.Quartz), "place", place, "spot", spot, "end", get_pos_x(), get_pos_y(), get_pos_z())
