# El mapa del tesoro: 407 letras, 33 pasos

Vídeo: **El mapa del tesoro: 407 letras, 33 pasos** (The Farmer Was Replaced, DLC de minería). Quinto vídeo de la serie de minería.

- **Encontrarlo**: el dron cava hasta la capa de basalto. `measure()` sobre el basalto devuelve una tupla con la `(x, y)`
  del mapa, que está justo debajo. En la partida `tutorial` (6 × 6) el mapa está a unos 84 bloques de profundidad.
- **Leerlo**: `measure()` sobre el mapa devuelve el camino como una cadena de letras: N, E, S y W son direcciones y D es
  cavar. Se recorre con un `for`, un diccionario traduce cada letra a su dirección y un `if` separa la D.
- **Ojo**: la primera D del camino ya es cavar dentro del mapa. Un `dig()` de más antes de empezar deja todo el camino un
  bloque por debajo, y el cofre no aparece.
- **Sin rodeos**: el camino vuelve una y otra vez a bloques por los que ya pasó. `shortcut()` lo hace de cabeza antes de
  moverse: guarda cada bloque `(x, y, z)` en una lista y en un diccionario (bloque → puesto en la lista); si un bloque se
  repite, quita con `pop` todo lo que vino después. El oro depende de la longitud del mapa, no de lo que andas.

Medido en la partida `tutorial` (un dron), mapa a mapa:

| Forma | Letras | Pasos | Oro | Bajar hasta el mapa | Seguirlo |
|---|---|---|---|---|---|
| Al pie de la letra | 207 | 207 | 208 | 194 s | 28,2 s |
| Al pie de la letra | 161 | 161 | 162 | 170 s | 19,8 s |
| Sin rodeos | 407 | 33 | 408 | 149 s | 20,5 s |
| Sin rodeos | 82 | 20 | 83 | 150 s | 13,8 s |

| Archivo | Qué hace |
|---|---|
| [`treasure.py`](treasure.py) | `find_map()`, `follow()` y `shortcut()`. |
| [`treasure_follow.py`](treasure_follow.py) | Sigue cada mapa tal cual. |
| [`treasure_shortcut.py`](treasure_shortcut.py) | Sigue cada mapa sin rodeos. |
| [`treasure_stats.py`](treasure_stats.py) | Compra el mapa si hace falta y mide las dos formas, mapa a mapa. |
