# Laberintos con drones: un dron por camino

Vídeo: **Laberintos con drones: un dron por camino** (The Farmer Was Replaced).

El tesoro del laberinto con varios drones a la vez. Un laberinto nuevo no tiene bucles: en cada cruce los caminos se separan
y no se vuelven a juntar. Así que en cada cruce se lanza un dron por cada camino, y ninguno pisa el pasillo de otro. Si ya
están todos los drones ocupados, `spawn_drone` devuelve `None` y ese camino lo recorre el propio dron después, como el DFS de
un solo dron. Cuando alguien cosecha, el laberinto desaparece y todos los drones paran (`in_maze`).

Medido con `stats_maze_drones` en la partida de 6 × 6 con 4 drones (20 laberintos de cada):

| | Media | Mejor | Peor |
|---|---|---|---|
| 1 dron (`dfs`) | 2,49 s | 0,07 s | 4,82 s |
| 4 drones | 1,06 s | 0,07 s | 2,43 s |

`stats_maze_drones` hace `import dfs` (el programa del vídeo de los laberintos, en
[`../08-laberintos-mano-derecha-dfs`](../08-laberintos-mano-derecha-dfs)) e `import maze_drones`: los nombres de los archivos
importan.

| Archivo | Qué hace |
|---|---|
| [`maze_drones.py`](maze_drones.py) | Un dron por camino: en cada cruce, un dron nuevo por cada camino. |
| [`stats_maze_drones.py`](stats_maze_drones.py) | Segundos y ticks con un dron y con todos, en los mismos tipos de laberinto. |
