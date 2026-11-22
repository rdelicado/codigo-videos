# Gold of one minute with every drone, for each version of the maze program.
import maze_simple
import maze_reuse
import maze_guided

seconds = 60

# Does a reused maze pay at once, or everything at the final harvest?
def check_gold():
	clear()
	maze_simple.go_to(2, 2)
	maze_simple.create_maze()
	for i in range(3):
		maze_simple.dfs(set())
		gold = num_items(Items.Gold)
		use_item(Items.Weird_Substance, maze_simple.substance())
		quick_print("reuse", i + 1, "| gold:", num_items(Items.Gold) - gold)
	maze_simple.dfs(set())
	gold = num_items(Items.Gold)
	harvest()
	quick_print("harvest | gold:", num_items(Items.Gold) - gold)

# Each version for the same minute, passed as a function to measure.
def simple():
	maze_simple.run(seconds)

def reuse():
	maze_reuse.run(seconds)

def guided():
	maze_guided.run(seconds)

def measure(name, program):
	clear()
	gold = num_items(Items.Gold)
	start = get_time()
	ticks = get_tick_count()
	program()
	s = get_time() - start
	quick_print(name,
		"| gold:", num_items(Items.Gold) - gold,
		"| s:", s,
		"| ticks per s:", (get_tick_count() - ticks) / s)

# The whole farm: another test may have left it smaller.
set_world_size(32)
check_gold()
measure("simple", simple)
measure("reuse", reuse)
measure("guided", guided)
