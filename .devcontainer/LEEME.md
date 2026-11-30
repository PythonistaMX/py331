# Entorno de desarrollo propuesto para py601 (PySpark para ingeniería de datos: de DataFrames a Spark SQL)

Este directorio describe cómo abrir el curso en un contenedor listo para
trabajar: no hace falta instalar Spark a mano. El material de los cuadernos
y su orden los define el Experto docente.

Este curso no usa en el entorno las herramientas de tablas transaccionales
ni de catálogo compartido. Se ven en cursos posteriores de la serie. Las
consultas SQL se hacen con `spark.sql()`.

## Qué incluye

- Python 3.12 y Java 17 (Spark necesita Java; se instala el JDK 17, que es
  una versión que Spark 4.3 admite de forma oficial).
- PySpark **4.3.0**, con Spark SQL y la interfaz web de Spark en el puerto 4040.
- JupyterLab (puerto 8888), para abrir los cuadernos.

No hay servicios adicionales ni Docker Compose.

## Cómo abrirlo

En Visual Studio Code o GitHub Codespaces: «Reopen in Container».

Todos los cuadernos crean la sesión con el módulo `sesion_spark.py` de la
raíz del repositorio:

```python
from sesion_spark import crear_sesion

spark = crear_sesion("py601-mi-cuaderno")
```

La prueba automática del entorno está en `probar_entorno.py`.
