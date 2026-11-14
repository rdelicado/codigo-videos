# Calabazas con drones: 20 millones por minuto

Vídeo: **Calabazas con drones: 20 millones por minuto** (The Farmer Was Replaced).

La calabaza gigante con todos los drones, en un solo programa que vale para cualquier granja y cualquier número de drones.
Las casillas se ponen en fila, como una cinta (columna a columna), y la cinta se corta en tantos trozos como drones. Cada
dron planta su trozo, riega y vuelve solo a sus calabazas pendientes, con su propia lista: los drones no comparten memoria y
aquí no les hace falta. Nadie cosecha hasta que han terminado todos, y entonces cosecha uno solo.

Medido con `measure_pumpkins`:

| Granja | Drones | Segundos por gigante | Calabazas por gigante |
|---|---|---|---|
| 6 × 6 | 1 | 14,18 · 14,70 · 11,03 · 11,44 · 11,07 (media 12,5) | 432 |
| 6 × 6 | 4 | 4,51 · 4,16 · 4,31 · 3,87 · 4,75 (media 4,3) | 432 |
| 10 × 10 | 32 | 2,59 · 3,55 · 3,26 · 3,35 · 3,02 (media 3,2) | 307 200 |
| 32 × 32 | 32 | de 7,51 a 14,05 (media 9,3) | 3 145 728 |

Las calabazas por gigante dependen del nivel de Calabazas de cada partida (nivel 2 en la de 6 × 6, nivel 10 en las otras).
En 32 × 32 salen 20,3 millones de calabazas por minuto: lo que pide el logro As de las calabazas.

`measure_pumpkins` hace `import pumpkin_drones`: el nombre del archivo importa.

| Archivo | Qué hace |
|---|---|
| [`pumpkin_drones.py`](pumpkin_drones.py) | La calabaza gigante repartida entre todos los drones. |
| [`measure_pumpkins.py`](measure_pumpkins.py) | Segundos y calabazas de cada gigante, con un dron y con todos. |
