# Both ways in the same ten simulated farms.
owned = {}
for u in Unlocks:
	if num_unlocked(u) > 0:
		owned[u] = num_unlocked(u)
owned[Unlocks.Mushrooms] = 1
for seed in range(1, 11):
	for way in ["near", "drawers"]:
		simulate("mushroom_probe", owned, {}, {"way": way, "s": seed}, seed, 10000)
quick_print("done")
