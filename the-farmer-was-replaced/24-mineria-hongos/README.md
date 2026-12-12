# Un cajón para cada hongo: de 37 a 70

Vídeo: **Un cajón para cada hongo: de 37 a 70** (The Farmer Was Replaced, DLC de minería). Séptimo vídeo de la serie de minería.

- **La regla**: bajo tierra hay una capa de hongos de seis tipos; `measure()` da el tipo, de 0 a 5. Si un hongo cae encima de
  otro igual, los dos se cosechan y dan 1 hongo. Si lo cavas, no da nada.
- **`push(direction)`** mueve el bloque que está debajo del dron a la casilla de al lado, si allí el suelo está más bajo.
- **Empujar al vecino** (`mushroom_near.py`): si uno de los cuatro vecinos es igual, empujar; si no, cavar.
- **Un cajón por tipo** (`mushroom_drawers.py`): la columna 0 son seis cajones y el tipo es la fila. Van un bloque más hondos que
  el pasillo (la columna 1) para que el segundo hongo todavía pueda caer encima del primero.
- **El reto**: si una casilla queda más de 3 bloques por debajo de la de al lado, la de al lado se desmorona y se pierden
  hongos. ¿Cómo abrirías los cajones para que no pase?

Medido en las mismas 10 granjas simuladas de 6 × 6, con un dron (el tiempo no cuenta la bajada hasta la capa):

| Forma | Hongos | Por granja | Tiempo por granja |
|---|---|---|---|
| Empujar al vecino | 321 | 32,1 | 99,8 s |
| Un cajón por tipo | 592 | 59,2 | 152,6 s |

| Archivo | Qué hace |
|---|---|
| [`mushrooms.py`](mushrooms.py) | Lo común: `go_to()`, `on_mushroom()` y `uncover()`, que baja toda la granja hasta la capa. |
| [`mushroom_near.py`](mushroom_near.py) | La primera idea: empujar al vecino igual. |
| [`mushroom_drawers.py`](mushroom_drawers.py) | El programa del vídeo: cajones, pasillo y reparto. |
| [`mushroom_stats.py`](mushroom_stats.py) | Mide las dos formas en 10 granjas con `simulate`, aunque no tengas el desbloqueo comprado. |
| [`mushroom_probe.py`](mushroom_probe.py) | Una granja simulada: hongos y segundos. |
