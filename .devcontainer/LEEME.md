# Entorno de desarrollo propuesto para py601 (Ingeniería de datos con PySpark)

Entorno técnico de py601. El material didáctico y el orden de los cuadernos los define el Experto docente. Las versiones siguen su especificación del 28-nov-2026. Delta Lake y la introducción a Unity Catalog OSS quedan dentro de py601 (no hay un curso py335 aparte). Las consultas SQL se hacen con `spark.sql()`.

## Qué incluye

- Python 3.12 y **JDK** 17 (JBang no funciona solo con JRE).
- PySpark **4.1.1** y Delta Lake (`delta-spark` **4.3.1**), Spark SQL e interfaz de Spark en el puerto 4040.
- JupyterLab (puerto 8888).
- Unity Catalog OSS **0.7.0** arrancado **bajo demanda en el mismo contenedor** (`scripts/iniciar_uc.sh`, JBang), puerto 8080. No hay servicio de Docker Compose ni Docker-en-Docker.
- Los JAR de Delta (`delta-spark_4.1_2.13:4.3.1`) y del conector (`unitycatalog-spark_4.1_2.13:0.7.0`) van **horneados en la imagen**.

## Cómo abrirlo

En Visual Studio Code o GitHub Codespaces: «Reopen in Container».

```bash
./scripts/iniciar_uc.sh    # cuando haga falta el catálogo
```

Todos los cuadernos crean la sesión con el módulo `sesion_spark.py` de la raíz del repositorio:

```python
from sesion_spark import crear_sesion

spark = crear_sesion("py601-mi-cuaderno")                  # Spark + Delta
spark = crear_sesion("py601-mi-cuaderno", con_unity=True)  # además UC OSS (servidor arrancado)
```

La prueba automática está en `probar_entorno.py`. Para detener el servidor: `./scripts/detener_uc.sh`.

El directorio `uc-server/` está en `.gitignore` (el servidor puede escribir `token.txt` y llaves).

## Autenticación

El servidor local arranca con la autorización desactivada. El conector exige un `auth.type`; se usa `static` y el marcador documentado `not-used`, que no es un secreto. Si se habilita autorización, el token va en `UC_TOKEN` y no se guarda en el repositorio.
