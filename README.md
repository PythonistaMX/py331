# py601

Ingeniería de datos con PySpark.

Curso de PySpark, Spark SQL y Delta Lake, con una introducción breve a Unity Catalog open source.

El entorno reproducible está en `.devcontainer/`. Arranque de Unity Catalog OSS bajo demanda: `scripts/iniciar_uc.sh`. Las consultas SQL se hacen con `spark.sql()`, no con extensiones de celda. Todos los cuadernos crean la sesión con `sesion_spark.crear_sesion()` (módulo en la raíz; Unity Catalog solo con `con_unity=True`).

## Licencias

- El código se publica bajo la licencia MIT (véase `LICENSE`).
- El contenido se publica bajo [Creative Commons Atribución 4.0 Internacional](http://creativecommons.org/licenses/by/4.0/).

Pythonista®. 2017-2027.

Los cuadernos en `legado/` son material de origen de los repositorios previos y no forman parte del temario vigente.
