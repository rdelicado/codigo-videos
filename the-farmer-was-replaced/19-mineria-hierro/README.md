# Hierro: a ciegas contra el imán

Vídeo: **Hierro: a ciegas contra el imán** (The Farmer Was Replaced, DLC de minería). Segundo vídeo de la serie de minería.

Bajo la granja hay 32 bloques de tierra (z 0 a −31), luego 32 de roca (z −32 a −63) y otra vez tierra. El hierro solo
aparece dentro de la roca, en vetas pequeñas que también bajan. Dos formas de sacarlo:

- **A ciegas**: un pozo en cada casilla hasta dar con hierro. El pozo se rinde cuando llega a la tierra de debajo de la
  roca (`below_rock`).
- **El imán**: `prospect_iron()` no dice dónde está el hierro, sino hacia dónde dar un paso para acercarse al más
  cercano, y cada llamada cuesta 1 carbón, también cuando devuelve `None`. `None` quiere decir tres cosas (ya estás
  encima, no hay hierro a su alcance o no queda carbón): el `while` evita la tercera y en las otras dos se cava un
  bloque y se vuelve a preguntar. La respuesta se guarda en `d` para no pagar dos veces.

La veta se saca con `mine_vein`, la función recursiva del vídeo del carbón, que ahora también sigue el hierro hacia abajo.

Medido en la partida `tutorial` (6 × 6, un dron), con `iron_stats.py`:

| Programa | Segundos por vuelta | Carbón | Hierro | Carbón por hierro |
|---|---|---|---|---|
| A ciegas (1 vuelta) | 146,15 | 0 | 4 | — |
| Imán (2 vueltas) | 133,76 · 147,82 | 102 · 106 | 20 · 21 | 5,1 |
| Imán desde la roca (2 vueltas) | 98,99 · 118,8 | 53 · 41 | 12 · 8 | 4,7 |

El imán saca unas cinco veces más hierro que a ciegas en el mismo tiempo. Bajar primero a la roca sin preguntar gasta la
mitad de carbón, pero también saca la mitad de hierro: por cada hierro cuesta casi lo mismo. El imán ya da dirección
desde unos 8 bloques bajo la superficie, antes de llegar a la roca.

Los demás archivos hacen `import iron_vein` (y `iron_stats` importa los tres programas): el nombre del archivo importa.

| Archivo | Qué hace |
|---|---|
| [`iron_vein.py`](iron_vein.py) | `mine_vein()` (la veta, también hacia abajo) y `below_rock()` (ya no queda roca debajo). |
| [`iron_blind.py`](iron_blind.py) | A ciegas: un pozo por casilla. |
| [`iron_magnet.py`](iron_magnet.py) | El imán: `prospect_iron()` paso a paso (el programa del vídeo). |
| [`iron_magnet_rock.py`](iron_magnet_rock.py) | El imán, pero bajando primero a la roca sin preguntar. |
| [`iron_stats.py`](iron_stats.py) | Mide las tres formas: segundos, carbón gastado y hierro por vuelta. |
