# Entorno de desarrollo propuesto para py331 (PySpark y Spark SQL)

Propuesta local, **sin publicar**. El material didáctico y el orden de los cuadernos los define el Experto docente. Este directorio prepara el entorno técnico alineado con su especificación del 28-nov-2026.

Queda **pendiente** si el contenido se publica como un solo curso (py331, 38 h) o se divide en py331 + py335.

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

```python
from pathlib import Path
import sys
sys.path.insert(0, str(Path(".devcontainer").resolve()))
from sesion_spark import crear_sesion

spark = crear_sesion()
```

La prueba automática está en `probar_entorno.py`. Para detener el servidor: `./scripts/detener_uc.sh`.

El directorio `uc-server/` está en `.gitignore` (el servidor puede escribir `token.txt` y llaves).

## Autenticación

El servidor local arranca con la autorización desactivada. El conector exige un `auth.type`; se usa `static` y el marcador documentado `not-used`, que no es un secreto. Si se habilita autorización, el token va en `UC_TOKEN` y no se guarda en el repositorio.
