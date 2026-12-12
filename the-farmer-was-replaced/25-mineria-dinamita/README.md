# Un buscaminas que se resuelve solo

Vídeo: **Un buscaminas que se resuelve solo** (The Farmer Was Replaced, DLC de minería). Octavo vídeo de la serie de minería.

- **La regla**: bajo tierra hay una capa de dinamita y, debajo, una de hollín. Al quitar un bloque, `measure()` sobre el hollín dice
  cuántos bloques vivos hay en las ocho casillas de alrededor. Si cavas uno vivo, explota la capa entera.
- **Lo que da**: 1 de dinamita por cada bloque viejo y, al acabar, los vivos que has dejado rodeados, al cuadrado.
- **Todo o nada** (`settle`): si el número es 0, todas las casillas tapadas son seguras; si es igual que las tapadas, están todas vivas.
- **Comparar** (`compare`): si una pista está entera dentro de otra, se restan las casillas y los vivos, y sale una pista nueva.
- **El reto**: la granja 11 falla porque hay que juntar tres pistas. ¿Qué casilla es segura, y por qué?

Medido en las mismas 20 granjas simuladas de 6 × 6, con un dron (el tiempo no cuenta la bajada hasta la capa):

| Forma | Resueltas | Dinamita en total | Tiempo por granja |
|---|---|---|---|
| A ciegas | 0 de 20 | 169 | 1,7 s |
| Todo o nada | 14 de 20 | 838 | 10,7 s |
| Comparando pistas | 19 de 20 | 1026 | 14,0 s |

| Archivo | Qué hace |
|---|---|
| [`dynamite.py`](dynamite.py) | Lo común: `go_to()`, `uncover()`, que baja toda la granja hasta la capa, y `around()`, las casillas vecinas. |
| [`sweeper.py`](sweeper.py) | El programa del vídeo: todo o nada y comparar pistas. |
| [`two_rules.py`](two_rules.py) | El mismo sin comparar: cuando se atasca, adivina. |
| [`blind.py`](blind.py) | Cavar en orden, sin mirar los números. |
| [`dynamite_stats.py`](dynamite_stats.py) | Mide las tres formas en 20 granjas con `simulate`, aunque no tengas el desbloqueo comprado. |
| [`dynamite_probe.py`](dynamite_probe.py) | Una granja simulada: resultado, dinamita y segundos. |
