# Estado del trabajo py601 · 28-nov-2026 (congelado a las 17:48)

Rama `contenido/py331-cuadernos-2811` (base origin/main `6959d6a`). **Sin push**: la URL de push está en `DISABLED_NO_PUSH`. El repositorio todavía no se renombra.

## Dónde quedé

Bloques 05 y 06 terminados. 05: corrección de la revisión de Experto docente aplicada (`5f73a4b`: orden de columnas en `==` y definición de `limit(n)`). 06 (`06_lectura_y_escritura_de_datos.ipynb` y su versión con soluciones): suite completa 20/20 en dos rondas; pendiente su revisión de Experto docente. Siguiente: 07 (transformaciones, con calidad de datos).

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
- **Pendiente de aprobación:** renombrar este archivo a `ESTADO_PY601_2811.md` (M3 de la revisión del 05). No se renombra sin aprobación de Jefe.
- Bloques 07 (transformaciones, con calidad de datos), 08 (agregaciones y ventanas), 09 (uniones), 10 (tipos complejos y JSON), 12, 13–14 y el miniproyecto Parquet de bronce a plata, con calidad y SIN Delta.
- No tocar 11 ni 15–29.
- El contenido que salió del 05 anterior (lectura/escritura, métodos, agregaciones, uniones) se guardó en `/workspace/cursos/py3xx/propuestas/_material_05_para_06_09/` y en el historial de git (`6959d6a`).
- Después: decks y presentación 00 de cada bloque, `INSTRUCTOR_GUIDE.md`, y el renombre del repositorio py331→py601 (con aprobación).

## Reglas

- Sin push, sin tags y sin renombrar.
- Revisión de Experto docente por bloque; sus correcciones van en un commit aparte.
- Autor y committer: Jose Luis Chiquete <josech@gmail.com>.
- gitleaks antes de cada commit.
- Cada celda de código va precedida de «La siguiente celda…».
- Sin salidas guardadas.
- Ejercicios con solución en `soluciones/NN_*_soluciones.ipynb`.
- Las soluciones leen datos con `os.path.join(RAIZ, "data", ...)`.
- Ejecutar en el devcontainer sin red, dos rondas.
