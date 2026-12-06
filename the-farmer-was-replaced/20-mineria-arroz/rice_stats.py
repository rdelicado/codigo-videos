# Measures both ways: seconds per round and rice per round, printed to the output window.
import rice_farm
import rice_clear

def run_way(name, round_function, rounds):
	for r in range(rounds):
		time = get_time()
		rice = num_items(Items.Rice)
		round_function()
		seconds = get_time() - time
		got = num_items(Items.Rice) - rice
		quick_print(name, r + 1, seconds, got, got * 60 / seconds)

run_way("clear", rice_clear.clear_round, 3)
run_way("layers", rice_farm.rice_round, 3)
