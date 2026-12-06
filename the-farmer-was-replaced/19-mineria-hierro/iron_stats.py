# Measures each way for a few rounds: seconds, coal spent and iron mined, printed to the output window.
# import with the file name: iron_blind.blind_round is the function blind_round of iron_blind.py.
import iron_blind
import iron_magnet
import iron_magnet_rock

# Runs a round function several times and prints, per round: name, round, seconds, coal spent, iron mined.
def run_way(name, round_function, rounds):
	for r in range(rounds):
		time = get_time()
		coal = num_items(Items.Coal)
		iron = num_items(Items.Iron)
		round_function()
		quick_print(name, r + 1, get_time() - time, coal - num_items(Items.Coal), num_items(Items.Iron) - iron)

run_way("blind", iron_blind.blind_round, 1)
run_way("magnet", iron_magnet.magnet_round, 2)
run_way("magnet_rock", iron_magnet_rock.magnet_round, 2)
