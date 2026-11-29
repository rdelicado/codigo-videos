# The lab: four farm sizes, with and without water, average of five seeds each.
# Measured (200 000 carrots, seconds, dry / watered): 3x3 291.7 / 95.5, 4x4 176.3 / 98.0,
# 6x6 93.5 / 108.2, 8x8 110.9 / 137.7.

items = {
	Items.Hay: 1000000000,
	Items.Wood: 1000000000,
	Items.Water: 1000000000
}

for size in [3, 4, 6, 8]:
	for level in [0, 0.75]:
		total = 0
		# Both options are tested with the same seeds.
		for seed in range(1, 6):
			settings = {"size": size,
				"water_level": level,
				"goal": 200000}
			# A fake farm: your real farm stays as it was.
			seconds = simulate("water_test",
				Unlocks, items, settings,
				seed, 10000)
			total += seconds
		quick_print("size", size,
			"water", level,
			"average", total / 5)
