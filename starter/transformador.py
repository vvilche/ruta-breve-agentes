"""transformador.py — CLI del proyecto.

  python transformador.py normalizar   lee las dos fuentes y cuenta
  python transformador.py reporte      emite data/reporte.csv y data/resumen.txt

Exit codes:
  0  todo bien
  1  error inesperado (bug)
  2  datos invalidos (la fuente no cumple el contrato)
  3  el resultado no pasa la evaluacion
  64 uso incorrecto
"""
from __future__ import annotations

import sys
from pathlib import Path

from clasificar import clasificar
from contrato import FilaInvalida
from evaluar import COLUMNAS, escribir, evaluar
from normas import leer_todo

RAIZ = Path(__file__).resolve().parent
DATOS = RAIZ / "data"
FUENTES = [DATOS / "cartas_ejemplo.csv", DATOS / "cartas_ejemplo.xlsx"]
SALIDA = DATOS / "reporte.csv"
RESUMEN = DATOS / "resumen.txt"


def _todas() -> tuple[list, dict]:
    """Lee todas las fuentes y devuelve (cartas, conteo_por_fuente).

    Deduplica por numero de carta: las dos fuentes traen las mismas cartas, y
    contarlas dos veces es el error que hace que el total no cuadre. Cuando dos
    fuentes coinciden en el numero, se conserva la primera y se deja constancia
    de cuantas se descartaron.
    """
    cartas = []
    conteo = {}
    vistos = set()
    duplicadas = 0
    for fuente in FUENTES:
        leidas = leer_todo(fuente)
        conteo[fuente.name] = len(leidas)
        for c in leidas:
            if c.numero in vistos:
                duplicadas += 1
                continue
            vistos.add(c.numero)
            cartas.append(c)
    if duplicadas:
        print(f"aviso: {duplicadas} cartas repetidas entre fuentes; se conservo la primera",
              file=sys.stderr)
    return cartas, conteo


def _fila(c) -> dict:
    return {
        "carta": c.numero,
        "empresa": c.empresa,
        "rut": c.rut,
        "tipo": c.tipo,
        "instalacion": "",
        "mora_dias": "" if c.mora_dias is None else c.mora_dias,
        "nivel": clasificar(c.mora_dias),
    }


def cmd_normalizar() -> int:
    cartas, conteo = _todas()
    for nombre, n in conteo.items():
        print(f"{nombre}: {n} cartas")
    print(f"total: {len(cartas)}")
    return 0


def cmd_reporte() -> int:
    cartas, conteo = _todas()
    filas = [_fila(c) for c in cartas]
    # el numero se escribe como int para que el CSV no lo lea como texto
    for f in filas:
        f["mora_dias"] = "" if f["mora_dias"] == "" else f["mora_dias"]

    errores = evaluar(filas)
    if errores:
        for e in errores:
            print(f"FALLA: {e}")
        return 3

    escribir(filas, SALIDA)
    criticas = sum(1 for f in filas if f["nivel"] == "critico")
    alertas = sum(1 for f in filas if f["nivel"] == "alerta")
    sin_dato = sum(1 for f in filas if f["nivel"] == "sin dato")
    RESUMEN.write_text(
        f"cartas: {len(filas)}\n"
        f"criticas: {criticas}\n"
        f"alertas: {alertas}\n"
        f"sin dato: {sin_dato}\n",
        encoding="utf-8",
    )
    print(f"ok: {len(filas)} cartas -> {SALIDA}")
    return 0


COMANDOS = {"normalizar": cmd_normalizar, "reporte": cmd_reporte}


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] not in COMANDOS:
        print("uso: python transformador.py normalizar|reporte", file=sys.stderr)
        return 64
    try:
        return COMANDOS[argv[1]]()
    except FilaInvalida as e:
        print(f"datos invalidos: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
