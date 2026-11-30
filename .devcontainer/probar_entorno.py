#!/usr/bin/env python3
"""Prueba de Spark SQL, Delta Lake (CREATE, UPDATE, MERGE, time travel) y UC OSS."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sesion_spark import crear_sesion  # noqa: E402

REPO = Path(__file__).resolve().parents[1]


def _versiones(spark) -> dict[str, str]:
    import platform

    import delta
    import pyspark

    java = spark._jvm.System.getProperty("java.version")
    jars_dir = Path(os.environ.get("SPARK_EXTRA_JARS_DIR", "/opt/spark-jars"))
    jars = sorted(p.name for p in jars_dir.glob("*.jar")) if jars_dir.is_dir() else []
    return {
        "python": platform.python_version(),
        "java": java,
        "java_home": os.environ.get("JAVA_HOME", ""),
        "pyspark": pyspark.__version__,
        "delta-spark": getattr(delta, "__version__", "desconocida"),
        "spark_runtime": spark.version,
        "jars_horneados": str(len(jars)),
    }


def _asegurar_uc() -> str:
    uri = os.environ.get("UC_URI", "http://localhost:8080").strip()
    if not uri:
        return "OMITIDA: no hay UC_URI"
    script = REPO / "scripts" / "iniciar_uc.sh"
    if not script.is_file():
        return "OMITIDA: no está scripts/iniciar_uc.sh"
    env = os.environ.copy()
    # Evitar que un arranque de prueba ensucie el árbol si UC_HOME no está.
    env.setdefault("UC_HOME", str(REPO / "uc-server"))
    proc = subprocess.run(
        ["bash", str(script)],
        env=env,
        check=False,
        capture_output=True,
        text=True,
    )
    # No se imprime el log del servidor (puede mencionar rutas de token).
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout or "").strip().splitlines()
        ultimo = err[-1] if err else f"código {proc.returncode}"
        raise RuntimeError(f"iniciar_uc.sh falló: {ultimo}")
    msg = (proc.stdout or "").strip().splitlines()
    return msg[-1] if msg else "OK"


def _avisos_ivy() -> list[str]:
    avisos = []
    for ruta in (
        Path.home() / ".ivy2" / "cache",
        Path.home() / ".ivy2" / "jars",
        Path.home() / ".cache" / "coursier",
    ):
        if ruta.exists() and any(ruta.rglob("*.jar")):
            avisos.append(f"existe caché {ruta}")
    return avisos


def probar_spark_sql(spark) -> None:
    filas = spark.sql("SELECT 1 + 1 AS dos").collect()
    if filas[0]["dos"] != 2:
        raise AssertionError(f"Spark SQL inesperado: {filas}")
    print("OK Spark SQL: SELECT 1+1 -> 2")


def probar_delta(spark, raiz: Path) -> None:
    tabla = raiz / "delta" / "personas"
    if tabla.exists():
        shutil.rmtree(tabla)
    spark.sql(
        f"""
        CREATE TABLE delta.`{tabla}` USING DELTA AS
        SELECT col1 AS id, col2 AS nombre FROM VALUES (1, 'ana'), (2, 'bruno'), (3, 'carla')
        """
    )
    spark.sql(f"UPDATE delta.`{tabla}` SET nombre = 'ana-m' WHERE id = 1")
    spark.sql(
        f"""
        MERGE INTO delta.`{tabla}` AS t
        USING (SELECT col1 AS id, col2 AS nombre FROM VALUES (3, 'carla-m'), (4, 'diego')) AS s
        ON t.id = s.id
        WHEN MATCHED THEN UPDATE SET t.nombre = s.nombre
        WHEN NOT MATCHED THEN INSERT (id, nombre) VALUES (s.id, s.nombre)
        """
    )
    actual = {r["id"]: r["nombre"] for r in spark.sql(f"SELECT * FROM delta.`{tabla}`").collect()}
    esperado = {1: "ana-m", 2: "bruno", 3: "carla-m", 4: "diego"}
    if actual != esperado:
        raise AssertionError(f"Delta actual {actual} != {esperado}")
    v0 = [
        (r["id"], r["nombre"])
        for r in spark.sql(f"SELECT * FROM delta.`{tabla}` VERSION AS OF 0 ORDER BY id").collect()
    ]
    if v0 != [(1, "ana"), (2, "bruno"), (3, "carla")]:
        raise AssertionError(f"Time travel VERSION AS OF 0 inesperado: {v0}")
    print("OK Delta: CREATE, UPDATE, MERGE y VERSION AS OF 0")


def probar_unity(spark) -> str:
    catalogo = os.environ.get("UC_CATALOG", "unity")
    compartido = Path(os.environ.get("UC_SHARED_PATH", "/tmp/uc-docs"))
    compartido.mkdir(parents=True, exist_ok=True)
    ubicacion = compartido / "curso" / "demo_delta"
    if ubicacion.exists():
        shutil.rmtree(ubicacion)

    spark.sql("SHOW CATALOGS").show()
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalogo}.curso")
    nombres = [str(r[0]) for r in spark.sql(f"SHOW SCHEMAS IN {catalogo}").collect()]
    if not any("curso" in n for n in nombres):
        raise AssertionError(f"No aparece el schema curso: {nombres}")

    spark.sql(
        f"""
        CREATE TABLE {catalogo}.curso.demo_delta (id INT, nombre STRING)
        USING DELTA
        LOCATION '{ubicacion}'
        """
    )
    spark.sql(f"INSERT INTO {catalogo}.curso.demo_delta VALUES (1, 'ana')")
    filas = spark.sql(f"SELECT * FROM {catalogo}.curso.demo_delta").collect()
    if len(filas) != 1 or filas[0]["id"] != 1:
        raise AssertionError(f"Tabla UC inesperada: {filas}")
    tablas = spark.sql(f"SHOW TABLES IN {catalogo}.curso").collect()
    print(f"OK Unity Catalog: schema curso y tabla Delta demo_delta ({len(tablas)} tabla(s))")
    return "OK"


def main() -> int:
    print("=== Arranque de Unity Catalog (bajo demanda) ===")
    try:
        print(" ", _asegurar_uc())
        uc_lista = True
    except Exception as exc:  # noqa: BLE001
        print(f"FALLO al arrancar UC: {type(exc).__name__}: {exc}")
        uc_lista = False

    print("=== Versiones ===")
    spark = crear_sesion(app_name="py601-prueba", con_unity=uc_lista)
    vers = _versiones(spark)
    for k, v in vers.items():
        print(f"  {k}: {v}")

    ivy = Path.home() / ".ivy2"
    ivy_antes = ivy.exists()
    codigo = 0
    try:
        probar_spark_sql(spark)
        with tempfile.TemporaryDirectory(prefix="py601-delta-") as tmp:
            probar_delta(spark, Path(tmp))
        if uc_lista:
            try:
                print("  resultado UC:", probar_unity(spark))
            except Exception as exc:  # noqa: BLE001
                print(f"FALLO Unity Catalog: {type(exc).__name__}: {exc}")
                codigo = 2
        else:
            codigo = 2
        for a in _avisos_ivy():
            print("AVISO:", a)
        print(f"ivy2 existía antes: {ivy_antes}; existe ahora: {ivy.exists()}")
        if codigo == 0:
            print("=== Prueba completa OK ===")
        return codigo
    finally:
        try:
            spark.stop()
        except Exception:
            pass


if __name__ == "__main__":
    sys.exit(main())
