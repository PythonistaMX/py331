#!/usr/bin/env python3
"""Comprobaciones estáticas de los cuadernos, sin ejecutarlos.

Valida la estructura (nbformat), que no haya salidas guardadas y que el
pie incluya 2017-2027. También comprueba las etiquetas de omisión: toda
celda con una etiqueta requiere-* debe llevar también skip-execution, y
toda celda omitida debe declarar un motivo requiere-*.

Aplica las mismas reglas a las lecciones de la raíz, a soluciones/ (si
existen) y a ejercicios/ (si existen). El logo de portada, incluido el
../img/ de los cuadernos en soluciones/, lo comprueba
validar_pythonista.py. No exige la fórmula «La siguiente celda»
(decisión de José Luis para py331). No ejecuta lecciones. Omite legado/.
"""

from __future__ import annotations

import glob
import os
import sys

import nbformat

PIE = "2017-2027"
REQUIERE_CONOCIDAS = {"requiere-red", "requiere-uc"}
EXIGIR_CUADERNOS_DE_LECCION = True


def fuente(cell) -> str:
    src = cell.source
    if isinstance(src, list):
        return "".join(src)
    return src or ""


def etiquetas(cell) -> list[str]:
    return list((cell.metadata or {}).get("tags") or [])


def listar(patrones: list[str]) -> list[str]:
    rutas: list[str] = []
    for patron in patrones:
        rutas += sorted(glob.glob(patron))
    return [
        p
        for p in rutas
        if "Copy" not in os.path.basename(p) and not p.startswith("legado" + os.sep)
    ]


def lecciones_raiz() -> list[str]:
    return listar(["[0-9][0-9]_*.ipynb"])


def principales() -> list[str]:
    return listar(
        [
            "[0-9][0-9]_*.ipynb",
            os.path.join("soluciones", "[0-9][0-9]_*_soluciones.ipynb"),
        ]
    )


def enunciados() -> list[str]:
    return listar([os.path.join("ejercicios", "[0-9][0-9]_*.ipynb")])


def todos() -> list[str]:
    return principales() + enunciados()


def avisar_carpetas_opcionales() -> None:
    if not os.path.isdir("soluciones"):
        print("[VALIDACIÓN] La carpeta soluciones/ aún no existe; se omite.")
    elif not listar(
        [os.path.join("soluciones", "[0-9][0-9]_*_soluciones.ipynb")]
    ):
        print("[VALIDACIÓN] No hay cuadernos en soluciones/; se omite esa carpeta.")
    if not os.path.isdir("ejercicios"):
        print("[VALIDACIÓN] La carpeta ejercicios/ aún no existe; se omite.")
    elif not enunciados():
        print("[VALIDACIÓN] No hay cuadernos en ejercicios/; se omite esa carpeta.")


def comprobar_salidas(path: str, nb) -> list[str]:
    fallas: list[str] = []
    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        salidas = cell.get("outputs") or []
        if salidas:
            fallas.append(f"{path} celda {i}: tiene salidas guardadas")
        if cell.get("execution_count") is not None:
            fallas.append(f"{path} celda {i}: tiene execution_count")
    return fallas


def comprobar_pie(path: str, nb) -> list[str]:
    textos = [fuente(c) for c in nb.cells]
    if any(PIE in t for t in textos):
        return []
    return [f"{path}: falta el pie {PIE}"]


def comprobar_etiquetas_omision(path: str, nb) -> list[str]:
    fallas: list[str] = []
    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        tags = etiquetas(cell)
        motivos = [t for t in tags if t.startswith("requiere-")]
        desconocidos = [t for t in motivos if t not in REQUIERE_CONOCIDAS]
        # requiere-uc se ejecuta en la CI si el servidor está arriba, así que
        # no exige skip-execution; las demás sí (se omiten siempre).
        omitibles = [t for t in motivos if t != "requiere-uc"]
        omitida = "skip-execution" in tags
        if desconocidos:
            fallas.append(
                f"{path} celda {i}: etiqueta desconocida {', '.join(desconocidos)} "
                f"(válidas: {', '.join(sorted(REQUIERE_CONOCIDAS))})"
            )
        if omitibles and not omitida:
            fallas.append(
                f"{path} celda {i}: tiene {', '.join(omitibles)} "
                "pero le falta skip-execution"
            )
        if omitida and not motivos:
            fallas.append(
                f"{path} celda {i}: tiene skip-execution pero le falta "
                "una etiqueta requiere-* (por ejemplo, requiere-red)"
            )
    return fallas


def main() -> int:
    if not lecciones_raiz():
        if EXIGIR_CUADERNOS_DE_LECCION:
            print(
                "[VALIDACIÓN] No hay cuadernos de lección en la raíz.",
                file=sys.stderr,
            )
            return 1
        print(
            "::warning::No se encontraron cuadernos de lección "
            "([0-9][0-9]_*.ipynb) en la raíz; se omite esa comprobación."
        )

    avisar_carpetas_opcionales()

    rutas = todos()
    if not rutas:
        print("[VALIDACIÓN] No hay cuadernos que validar.")
        return 0

    fallas: list[str] = []
    for path in rutas:
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        fallas.extend(comprobar_salidas(path, nb))
        fallas.extend(comprobar_pie(path, nb))
        fallas.extend(comprobar_etiquetas_omision(path, nb))
        print(f"[OK] {path}")

    if fallas:
        print("\n[VALIDACIÓN] Fallaron:", *fallas, sep="\n  - ")
        return 1
    print(
        f"[VALIDACIÓN] Comprobaciones estáticas correctas "
        f"en {len(rutas)} cuadernos."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
