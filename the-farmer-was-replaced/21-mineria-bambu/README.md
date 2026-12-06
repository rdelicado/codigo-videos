# Bambú al cuadrado

Vídeo: **Bambú al cuadrado: 121 de una caña** (The Farmer Was Replaced, DLC de minería). Cuarto vídeo de la serie de minería.

El bambú crece un bloque por segundo y se para en cada uno de sus tres frutos hasta que el dron se lo quita; después del
tercero ya no crece más. Al cortarlo das el cuadrado de los trozos: cortado en el primer fruto (6 trozos) da 36; con sus
tres frutos quitados (11 trozos), 121.

- El dron no puede bajar con `hover` encima de una caña: trabaja desde dos pasillos vacíos (columnas 0 y 3) y entra de
  lado, a la altura del fruto (`hover(measure(d))`, `move(d)` y volver). El pasillo 0 llega también a la columna 5, porque
  la granja da la vuelta por el borde: 24 cañas, todas junto a un pasillo.
- No hace falta preguntarle a la caña si está lista: crece exactamente un bloque por segundo. El diccionario `ready`
  guarda, para cada posición `(x, y)`, el segundo en que estará su siguiente fruto.
- Dos formas de cortar: entera (`hover(0)`, replantar: 1 arroz) o desde la altura 1 (un trozo menos, 100 en vez de 121,
  pero la base vuelve a crecer y no gasta arroz).

Medido en la partida `tutorial` (6 × 6, un dron), un minuto cada forma con `bamboo_stats.py`:

| Forma | Bambú | Arroz gastado |
|---|---|---|
| Cortar en el primer fruto | 3477 | 205 |
| 3 frutos y replantar | 6421 | 72 |
| 3 frutos y dejar la base | 5900 | 24 |

| Archivo | Qué hace |
|---|---|
| [`bamboo_farm.py`](bamboo_farm.py) | `plant_farm()`, `tend()` (una caña vista desde el pasillo) y `bamboo_run()`. |
| [`bamboo_stats.py`](bamboo_stats.py) | Mide las tres formas: bambú y arroz en un minuto. |
