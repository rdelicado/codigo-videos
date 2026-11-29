# Faster version: every column is sorted while it is planted, in a single walk.
# Twenty seeds: 55.60 s on average before, 54.16 s now (faster in 12 of 20). Leaderboard: 54.843 s.

from cactus_drones import go_to_column, go_to_row, in_parallel

# Put the cactus under the drone among the i sorted cactus behind it, then come back.
def insert(i, forward, back):
	j = i
	# At j = 0 'behind' would be the other edge of the farm.
	while j > 0:
		if measure(back) > measure():
			swap(back)
			move(back)
			j -= 1
		else:
			break
	for _ in range(i - j):
		move(forward)

def column(x):
	go_to_column(x)
	go_to_row(0)
	for i in range(get_world_size()):
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Cactus)
		# Sort it right after planting it.
		insert(i, North, South)
		move(North)

def row(y):
	go_to_row(y)
	go_to_column(0)
	for i in range(get_world_size()):
		insert(i, East, West)
		move(East)

def main():
	in_parallel(column)
	in_parallel(row)
	while not can_harvest():
		pass
	harvest()

if __name__ == "__main__":
	clear()
	while True:
		main()
