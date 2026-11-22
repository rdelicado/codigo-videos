# Un laberinto por dron: 2 millones de oro en un minuto

Vídeo: **Un laberinto por dron: As de los laberintos** (The Farmer Was Replaced).

La granja de 32 × 32 repartida en cuadrados de 5 × 5, un laberinto por dron, para el logro «As de los laberintos» (2 millones
de oro en 1 minuto). Con los laberintos a nivel 6, cada tesoro de un 5 × 5 da 25 × 32 = 800 de oro: hacen falta 2500 tesoros
en un minuto, unos 78 por dron, uno cada 0,77 s.

Tres versiones del mismo programa, medidas con `maze_stats` en la partida de 32 × 32 con 32 drones (un minuto cada una; el
tiempo es lo que dura el programa entero: el minuto más el último tesoro de cada dron):

| Versión | Qué cambia | Oro |
|---|---|---|
| [`maze_simple.py`](maze_simple.py) | El DFS del vídeo 8: volver al centro, crear el laberinto, buscar y cosechar | 1 372 800 en 61,7 s |
| [`maze_reuse.py`](maze_reuse.py) | Reutilizar el laberinto: la sustancia sobre el tesoro paga 800 al momento y lo mueve (hasta 300 veces) | 2 154 400 en 62,5 s |
| [`maze_guided.py`](maze_guided.py) | Reutilizar y probar primero las direcciones que acercan al tesoro (`measure()`) | 3 061 600 en 61,5 s |

[`maze_stats.py`](maze_stats.py) importa los tres (`import maze_simple`, `import maze_reuse`, `import maze_guided`: los nombres
de los archivos importan), comprueba que el laberinto reutilizado paga en cada tesoro y mide el oro de un minuto de cada versión.

Cada dron nuevo da 1000 vueltas sin hacer nada antes de crear su laberinto: el laberinto crece alrededor del dron que lo crea,
y el dron principal, que lo acaba de lanzar, todavía está encima. Sin esa espera, los setos lo atrapan.
