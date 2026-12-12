from quartz import find_quartz, go_to, dig_to, mine_vein

while num_items(Items.Iron) >= 3:
	clear()
	place = find_quartz()
	quick_print("quartz at", place)
	go_to(place[0], place[1])
	dig_to(place[2])
	mine_vein()
