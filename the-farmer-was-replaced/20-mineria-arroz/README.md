# Arroz: capa a capa contra clear

Vídeo: **Arroz: capa a capa contra clear** (The Farmer Was Replaced, DLC de minería). Tercer vídeo de la serie de minería.

El arroz solo crece en la capa de arcilla que hay bajo la tierra (en la partida del vídeo, a 19 bloques de la superficie y
de 2 bloques de grosor). Al plantar, la arcilla se convierte en terraza; cuando el arroz crece, la terraza se seca y ya no
se puede replantar. Dos formas de seguir:

- **Clear cada vez** (`rice_clear.py`): plantar toda la granja, cosechar y `clear()` para tener arcilla nueva. Cada vuelta
  se cava otra vez toda la tierra de encima.
- **Capa a capa** (`rice_farm.py`): cosechar, cavar el bloque seco y plantar en la arcilla de debajo, hasta que se acaba
  la capa. La tierra se cava una sola vez por vuelta.

La granja se recorre con `for` (sabes cuántas casillas tiene) y la bajada va con `while` (no sabes cuántos bloques hay).
En `tend()` son tres `if` seguidos y no `elif`, a propósito: cosechar deja la terraza seca, cavarla deja arcilla y en la
arcilla se planta, todo en la misma visita.

Medido en la partida `tutorial` (6 × 6, un dron), con `rice_stats.py`, tres vueltas de cada:

| Programa | Segundos por vuelta | Arroz por vuelta | Arroz por minuto |
|---|---|---|---|
| Clear cada vez | 45,91 · 41,24 · 46,58 | 36 | 48,6 |
| Capa a capa | 159,54 · 152,87 · 142,2 | 72 | 28,6 |

Capa a capa da el doble de arroz por vuelta, pero tarda más del triple: por minuto gana clear.

`rice_clear` hace `from rice_farm import plant_farm` y `rice_stats` importa los dos: el nombre del archivo importa.

| Archivo | Qué hace |
|---|---|
| [`rice_farm.py`](rice_farm.py) | Capa a capa: `plant_farm()` (bajar a la arcilla y plantar), `tend()` (una visita) y `rice_round()`. |
| [`rice_clear.py`](rice_clear.py) | Clear cada vez: plantar, cosechar y `clear()`. |
| [`rice_stats.py`](rice_stats.py) | Mide las dos formas: segundos y arroz por vuelta, y arroz por minuto. |
