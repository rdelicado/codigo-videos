# Both ways in the same ten simulated farms (one vein each).
owned = {}
for u in Unlocks:
	if num_unlocked(u) > 0:
		owned[u] = num_unlocked(u)
owned[Unlocks.Quartz] = 1
for seed in range(1, 11):
	for way in ["math", "guess"]:
		simulate("quartz_probe", owned, {Items.Iron: 2000}, {"way": way}, seed, 10000)
quick_print("done")
