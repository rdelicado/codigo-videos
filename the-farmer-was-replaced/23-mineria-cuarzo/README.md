# Pitágoras encuentra el cuarzo: 3 medidas bastan

Vídeo: **Pitágoras encuentra el cuarzo: 3 medidas bastan** (The Farmer Was Replaced, DLC de minería). Sexto vídeo de la serie de minería.

- **La varilla**: `prospect_quartz()` gasta 1 de hierro y devuelve la distancia en línea recta al bloque de cuarzo más
  cercano (o `None` si no llega a ninguno). No dice hacia dónde.
- **Frío o caliente** (`quartz_guess.py`): andar y volver a medir; si la distancia baja, seguir; si sube, volver atrás.
- **Pitágoras** (`quartz.py`): la distancia al cuadrado es `x² + y² + z²`. Tras un paso al este, al restar los cuadrados de
  las dos distancias desaparecen `y` y `z`, y queda `a² - b² = 2x - 1`, es decir, `x = (a² - b² + 1) / 2`. Con un paso al
  norte sale la `y`, y con la primera distancia, la profundidad.
- **Ojo con la altura**: al dar un paso el dron sale del agujero y sube. `step()` cava hasta la misma altura antes de
  medir; sin eso, en la granja del vídeo la cuenta daba `x = -51` en lugar de 5.

Medido en las mismas 10 granjas simuladas de 6 × 6 (una veta en cada una):

| Forma | Encuentra el cuarzo | Cuarzo | Hierro gastado* | Tiempo medio hasta el cuarzo |
|---|---|---|---|---|
| Frío o caliente | 10 de 10 | 33 | 95 | 85,8 s |
| Pitágoras | 10 de 10 | 33 | 30 | 74,7 s |

\* Descontando el hierro que el dron pica por el camino.

| Archivo | Qué hace |
|---|---|
| [`quartz.py`](quartz.py) | Las funciones: `steps_away()`, `step()`, `find_quartz()` y `mine_vein()`. |
| [`quartz_find.py`](quartz_find.py) | El programa del vídeo: busca y pica vetas mientras quede hierro. |
| [`quartz_guess.py`](quartz_guess.py) | La búsqueda a frío o caliente. |
| [`quartz_stats.py`](quartz_stats.py) | Mide las dos formas en las mismas 10 granjas (lanza `quartz_probe.py` con `simulate`). |
| [`quartz_probe.py`](quartz_probe.py) | Una granja simulada: hierro, segundos y cuarzo. |
