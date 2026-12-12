"""evaluar.py — capas 1, 2 y 3 de la evaluacion. Capa 4 (juicio) no va aca.

Capa 1: forma y escalares.
Capa 2: patrones de formato.
Capa 3: reglas del negocio, leidas del YAML.

Cada error es una linea de texto con nombre y numero: se lee en un log y se
cuenta en un CI.
"""
from __future__ import annotations

import re
from pathlib import Path

from clasificar import clasificar, reglas

COLUMNAS = ["carta", "empresa", "rut", "tipo", "instalacion", "mora_dias", "nivel"]
PATRON_RUT = re.compile(r"^\d{1,2}\.\d{3}\.\d{3}-[\dK]$")


def evaluar(cartas: list[dict]) -> list[str]:
    errores: list[str] = []

    # capa 1: forma y escalares
    if not cartas:
        return ["sin filas: el resultado vacio no es un exito"]
    for c in cartas:
        if list(c.keys()) != COLUMNAS:
            errores.append(f"columnas: {list(c.keys())} != {COLUMNAS}")
            break
    numeros = [c["carta"] for c in cartas]
    repetidos = sorted({n for n in numeros if numeros.count(n) > 1})
    if repetidos:
        errores.append(f"cartas duplicadas: {repetidos}")
    for c in cartas:
        if c["mora_dias"] not in (None, "") and int(c["mora_dias"]) < 0:
            errores.append(f"carta {c['carta']}: mora negativa")

    # capa 2: patrones
    for c in cartas:
        if c["rut"] and not PATRON_RUT.match(str(c["rut"])):
            errores.append(f"carta {c['carta']}: rut con formato raro {c['rut']!r}")

    # capa 3: reglas del negocio, desde data/reglas.yaml
    r = reglas()
    for c in cartas:
        mora = c["mora_dias"]
        esperado = clasificar(None if mora in (None, "") else int(mora))
        if c["nivel"] != esperado:
            errores.append(
                f"carta {c['carta']}: nivel {c['nivel']!r} != esperado {esperado!r} "
                f"(corte critico {r['corte_critico_dias']}, alerta {r['corte_alerta_dias']})"
            )
        if c["tipo"] not in r["tipos_validos"]:
            errores.append(f"carta {c['carta']}: tipo fuera de reglas {c['tipo']!r}")

    return errores


def escribir(cartas: list[dict], ruta: Path) -> None:
    import csv

    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNAS, delimiter=";")
        w.writeheader()
        w.writerows(cartas)
