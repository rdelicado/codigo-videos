# Leaderboard entry: harvest whole fields until reaching the goal of the cactus leaderboard.
# Result in the video: 56.059 s.

from cactus_drones import main

clear()
# 33 554 432 = one full 32x32 field. The run only counts if it ends.
while num_items(Items.Cactus) < 33554432:
	main()
