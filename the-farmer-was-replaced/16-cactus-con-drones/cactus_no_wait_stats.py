# Measures 5 fields of cactus_no_wait: seconds and cactus of each one (see output.txt).
from cactus_no_wait import *

clear()
for _ in range(5):
	start = get_time()
	cactus = num_items(Items.Cactus)
	main()
	quick_print("seconds:", get_time() - start, "cactus:", num_items(Items.Cactus) - cactus)
