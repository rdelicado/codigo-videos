# One simulated farm; way ("near" or "drawers") and s (the seed) come from the launcher.
from mushrooms import uncover
from mushroom_near import pair_near
from mushroom_drawers import pair_drawers
clear()
uncover()
t = get_time()
z = get_pos_z()
if way == "near":
	pair_near()
else:
	pair_drawers()
quick_print(way, "seed", s, "mushrooms", num_items(Items.Mushroom), "down_s", t, "pair_s", get_time() - t, "top_z", z)
