"""SparkSession con Delta Lake y, si el servidor está configurado, Unity Catalog OSS.

Los JAR se leen de SPARK_EXTRA_JARS_DIR (horneados en la imagen). No se usa
spark.jars.packages ni configure_spark_with_delta_pip, para no descargar
artefactos de Maven/Ivy en tiempo de ejecución. El servidor de UC OSS se
arranca bajo demanda con scripts/iniciar_uc.sh (JBang, puerto 8080).

Todos los cuadernos del curso crean su sesión así (se ejecutan desde la raíz
del repositorio):

    from sesion_spark import crear_sesion
    spark = crear_sesion("py331-<cuaderno>")

Los cuadernos que necesitan el catálogo llaman a
``crear_sesion(..., con_unity=True)`` con el servidor ya arrancado.
"""

from __future__ import annotations

import os
from pathlib import Path

from pyspark.sql import SparkSession

DEFAULT_JARS_DIR = "/opt/spark-jars"
DELTA_EXTENSION = "io.delta.sql.DeltaSparkSessionExtension"
DELTA_CATALOG = "org.apache.spark.sql.delta.catalog.DeltaCatalog"
UC_IMPL = "io.unitycatalog.spark.UCSingleCatalog"


def _lista_jars(directorio: str) -> list[str]:
    ruta = Path(directorio)
    if not ruta.is_dir():
        raise FileNotFoundError(
            f"No está el directorio de JAR horneados: {directorio}"
        )
    jars = sorted(str(p) for p in ruta.glob("*.jar"))
    if not jars:
        raise FileNotFoundError(f"No hay JAR en {directorio}")
    return jars


def crear_sesion(
    app_name: str = "py331-pyspark",
    con_unity: bool = False,
) -> SparkSession:
    """Crea una sesión local con Delta.

    Con ``con_unity=True`` y ``UC_URI`` definido, añade el catálogo de Unity
    Catalog OSS y lo deja como catálogo por omisión. Por omisión no se usa,
    porque el servidor de UC solo se arranca bajo demanda.
    """
    jars = _lista_jars(os.environ.get("SPARK_EXTRA_JARS_DIR", DEFAULT_JARS_DIR))
    classpath = os.pathsep.join(jars)

    builder = (
        SparkSession.builder.appName(app_name)
        .master("local[*]")
        .config("spark.jars", ",".join(jars))
        .config("spark.driver.extraClassPath", classpath)
        .config("spark.executor.extraClassPath", classpath)
        .config("spark.sql.extensions", DELTA_EXTENSION)
        .config("spark.sql.catalog.spark_catalog", DELTA_CATALOG)
        .config("spark.ui.port", "4040")
        .config("spark.jars.packages", "")
    )

    uc_uri = os.environ.get("UC_URI", "http://localhost:8080").strip()
    if con_unity and uc_uri:
        catalogo = os.environ.get("UC_CATALOG", "unity").strip() or "unity"
        auth_type = os.environ.get("UC_AUTH_TYPE", "static").strip() or "static"
        # El servidor oficial local tiene la autorización desactivada y acepta
        # cualquier valor. "not-used" es el marcador de la documentación, no un secreto.
        token = os.environ.get("UC_TOKEN", "not-used")
        builder = (
            builder.config(f"spark.sql.catalog.{catalogo}", UC_IMPL)
            .config(f"spark.sql.catalog.{catalogo}.uri", uc_uri)
            .config(f"spark.sql.catalog.{catalogo}.auth.type", auth_type)
            .config(f"spark.sql.catalog.{catalogo}.auth.token", token)
            .config("spark.sql.defaultCatalog", catalogo)
        )

    return builder.getOrCreate()
