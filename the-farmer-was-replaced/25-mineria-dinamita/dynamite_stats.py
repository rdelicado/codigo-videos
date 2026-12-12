# The three ways in the same twenty simulated farms, digging from the surface.
owned = {}
for u in Unlocks:
	if num_unlocked(u) > 0:
		owned[u] = num_unlocked(u)
owned[Unlocks.Mushrooms] = 1
owned[Unlocks.Dynamite] = 1
for seed in range(1, 21):
	for way in ["blind", "rules", "compare"]:
		simulate("dynamite_probe", owned, {}, {"way": way, "s": seed}, seed, 10000)
quick_print("done")
