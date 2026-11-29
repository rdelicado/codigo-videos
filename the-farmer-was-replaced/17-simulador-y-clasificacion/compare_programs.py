# Compare both race programs in the simulator with the same twenty seeds.

items = {
	Items.Pumpkin: 1000000000,
	Items.Power: 1000000000
}

for program in ["cactus_race", "cactus_fast_race"]:
	total = 0
	# With only five seeds the gain looked like 3.3 s; with twenty it is 1.4 s.
	for seed in range(1, 21):
		seconds = simulate(program,
			Unlocks, items, {},
			seed, 10000)
		quick_print(program, "seed", seed,
			"seconds", seconds)
		total += seconds
	quick_print(program, "average", total / 20)
