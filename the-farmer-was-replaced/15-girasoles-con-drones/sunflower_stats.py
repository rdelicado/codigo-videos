# Measures 5 rounds of sunflower_drones: seconds and net power of each one (see output.txt).
from sunflower_drones import *

clear()
for _ in range(5):
	start = get_time()
	power = num_items(Items.Power)
	main()
	quick_print("seconds:", get_time() - start, "power:", num_items(Items.Power) - power)
