# The same mazes solved by one drone (dfs.py, from the maze video) and by every drone (maze_drones.py):
# seconds and ticks until the treasure is harvested.
import dfs
import maze_drones

rounds = 20

def one_drone():
	dfs.dfs(set())
	harvest()

# the first drone waits until someone has harvested the treasure
def many_drones():
	maze_drones.explore(None)
	while maze_drones.in_maze():
		pass

def measure_solver(name, solve):
	total_ticks = 0
	total_s = 0
	for i in range(rounds):
		clear()
		maze_drones.create_maze()
		t0 = get_tick_count()
		s0 = get_time()
		solve()
		ticks = get_tick_count() - t0
		s = get_time() - s0
		# no new maze until every drone has finished
		while num_drones() > 1:
			pass
		total_ticks += ticks
		total_s += s
		quick_print(name, i + 1, "| ticks:", ticks, "| s:", s)
	quick_print("AVERAGE", name,
		"| ticks:", total_ticks / rounds,
		"| s:", total_s / rounds)

measure_solver("dfs", one_drone)
measure_solver("drones", many_drones)
