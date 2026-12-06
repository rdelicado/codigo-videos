# Rice the short way: plant the whole farm, harvest it, and clear() to get back fresh clay.
# Every round digs all the dirt again from the surface.
from rice_farm import plant_farm

def clear_round():
	clear()
	plant_farm()
	n = get_world_size()
	left = n * n
	while left > 0:
		for x in range(n):
			for y in range(n):
				if can_harvest():
					harvest()
					left = left - 1
				move(North)
			move(East)

if __name__ == "__main__":
	while True:
		clear_round()
