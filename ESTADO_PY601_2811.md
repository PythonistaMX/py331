# Estado del trabajo py601 · 28-nov-2026 (congelado a las 17:48)

Rama `contenido/py331-cuadernos-2811` (base origin/main `6959d6a`). **Sin push**: la URL de push está en `DISABLED_NO_PUSH`. El repositorio todavía no se renombra.

## Dónde quedé

Bloques 05 a 09 terminados. 09 (`09_uniones_de_dataframes.ipynb` y soluciones): hechos y dimensiones, tipos de unión (inner, left, right, full, semi, anti, cross), llaves NULL y repetidas, columnas ambiguas con alias, conciliación de filas, shuffle frente a broadcast con `explain()`; dos rondas en el devcontainer sin red, OK (soluciones con cwd `soluciones/`). Correcciones aplicadas en un commit aparte: 07 (datos del umbral «alto»: pedido 6 con 3 unidades, dos «alto», uno en la frontera) y 08 (lag en §10, acumulado en §10.1, agregaciones condicionales en §6.1); 07 y 08 con sus soluciones ejecutados una ronda, OK. 09 espera revisión de Experto docente. Siguiente: 10 (tipos complejos y JSON).

## Commits desde `9410b7e` (cherry-pick de la CI de soluciones/)

- `1c67c4e`: ajuste de 01–04 a py601 (título, recorrido, sin Delta ni Unity Catalog, definición de RDD en 03).
- `8a6158c`: correcciones de la revisión de B02 (sortBy muestrea, defaultMinPartitions, Py4J y traza, conjunción en 03).
- `8528bc0`: bloque 05 (cuaderno y soluciones). El commit de este archivo va encima (HEAD).

Las correcciones de B01 (`79e5951`) y las de B02 (`8a6158c`) ya están aplicadas.

## Ejecución

- Suite completa (14 cuadernos de la raíz y 6 soluciones), dos rondas OK tras el 06: 20/20 en cada una.
- 05 y su solución: una ronda OK tras la corrección.
- gitleaks sin hallazgos antes de cada commit.

## Qué falta

- Revisión de Experto docente del bloque 06.
- **Hecho:** este archivo se renombró de `ESTADO_PY701_2811.md` a `ESTADO_PY601_2811.md` (M3, aprobado por José Luis el 29-nov 12:23). No se renombra ningún otro archivo.
- Bloque 10 (tipos complejos y JSON), 12, 13–14 y el miniproyecto Parquet de bronce a plata, con calidad y SIN Delta.
- No tocar 11 ni 15–29.
- El contenido que salió del 05 anterior (lectura/escritura, métodos, agregaciones, uniones) se guardó en `/workspace/cursos/py3xx/propuestas/_material_05_para_06_09/` y en el historial de git (`6959d6a`).
- Después: decks y presentación 00 de cada bloque, `INSTRUCTOR_GUIDE.md`, y el renombre del repositorio py331→py601 (con aprobación).

## Reglas

- Sin push, sin tags y sin renombrar nada más (el renombre del repositorio y de la rama requiere aprobación).
- Revisión de Experto docente por bloque; sus correcciones van en un commit aparte.
- Autor y committer: Jose Luis Chiquete <josech@gmail.com>.
- gitleaks antes de cada commit.
- Cada celda de código va precedida de «La siguiente celda…».
- Sin salidas guardadas.
- Ejercicios con solución en `soluciones/NN_*_soluciones.ipynb`.
- Las soluciones leen datos con `os.path.join(RAIZ, "data", ...)`.
- Ejecutar en el devcontainer sin red, dos rondas.
