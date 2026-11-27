# Measures 1 field of cactus_one_drone: seconds and cactus (see output.txt).
from cactus_one_drone import *

clear()
for _ in range(1):
	start = get_time()
	cactus = num_items(Items.Cactus)
	main()
	quick_print("seconds:", get_time() - start, "cactus:", num_items(Items.Cactus) - cactus)
