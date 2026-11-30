# py601 · PySpark para ingeniería de datos: de DataFrames a Spark SQL

Curso de PySpark y Spark SQL. PySpark es la interfaz de Python para Apache Spark, un motor para procesar conjuntos de datos grandes. Spark SQL es el módulo de Spark que permite consultar esos datos con el lenguaje SQL.

El único requisito previo es Python. En este curso se aprende Spark desde cero.

El entorno reproducible está en `.devcontainer/`. Las consultas SQL se hacen con `spark.sql()`, no con extensiones de celda. Todos los cuadernos crean la sesión con `sesion_spark.crear_sesion()` (módulo en la raíz del repositorio).

El entorno de este curso no incluye Delta Lake (un formato de tablas) ni Unity Catalog (un catálogo de datos). Se cubren en los siguientes cursos de la serie, py611 y py621.

## Licencias

- El código se publica bajo la licencia MIT (véase `LICENSE`).
- El contenido se publica bajo [Creative Commons Atribución 4.0 Internacional](http://creativecommons.org/licenses/by/4.0/).

Pythonista®. 2017-2027.

Los cuadernos en `legado/` son material de origen de los repositorios previos y no forman parte del temario vigente.
