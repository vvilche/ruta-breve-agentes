"""normas.py — conversiones y lectura de las fuentes.

Responsabilidad unica: transformar lo que trae la fuente en un objeto Carta
valido. Si la fuente trae algo que no se puede normalizar, levanta FilaInvalida.
"""
from __future__ import annotations

import csv
import sys
from datetime import date, datetime
from pathlib import Path

import yaml

from contrato import Carta, FilaInvalida, validar

RAIZ = Path(__file__).resolve().parent
DATOS = RAIZ / "data"

SIN_DATO = {None, "", "-", "N/A", "s/i"}

# Un formato distinto en cada fuente. Se declara, no se adivina:
# 04-03-2026 es 4 de MARZO (%d-%m-%Y), no 3 de abril.
FORMATOS_FECHA = ("%d-%m-%Y", "%Y-%m-%d", "%d/%m/%Y")


def reglas() -> dict:
    return yaml.safe_load((DATOS / "reglas.yaml").read_text(encoding="utf-8"))


def a_mora(celda: object) -> int | None:
    """None solo cuando la fuente dice explicitamente que no hay dato."""
    if celda is None:
        return None
    if isinstance(celda, str):
        if celda.strip() in SIN_DATO:
            return None
        celda = celda.strip().replace(".", "").replace(",", ".")
    try:
        return int(float(celda))
    except (TypeError, ValueError) as e:
        raise FilaInvalida(f"mora no numerica: {celda!r}") from e


def a_fecha(texto: str) -> date:
    for formato in FORMATOS_FECHA:
        try:
            return datetime.strptime(str(texto).strip(), formato).date()
        except ValueError:
            continue
    raise FilaInvalida(f"fecha no reconocida: {texto!r}")


def normalizar_fila(fila: dict) -> Carta:
    c = Carta(
        numero=int(fila["carta"]),
        empresa=str(fila.get("empresa") or ""),
        rut=str(fila.get("rut") or ""),
        tipo=str(fila.get("tipo") or "").strip(),
        mora_dias=a_mora(fila.get("mora")),
        estado=str(fila.get("estado") or "").strip(),
    )
    validar(c)
    return c


def leer_csv(ruta: Path) -> list[Carta]:
    with open(ruta, encoding="utf-8", newline="") as f:
        filas = list(csv.DictReader(f, delimiter=";"))
    return [normalizar_fila(_renombrar(f)) for f in filas]


def leer_xlsx(ruta: Path, hoja: str = "Cartas") -> list[Carta]:
    from openpyxl import load_workbook

    wb = load_workbook(ruta, data_only=True)
    ws = wb[hoja]
    encabezados = [str(c.value).strip() for c in ws[1]]
    cartas = []
    for numero_fila, valores in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        fila = dict(zip(encabezados, valores))
        try:
            cartas.append(normalizar_fila(_renombrar(fila)))
        except FilaInvalida as e:
            # La fila mala es parte del ejercicio: se descarta y se reporta.
            # Lo que NO se puede hacer es tragarsela sin dejar rastro.
            print(f"descartada hoja {hoja}, fila {numero_fila}: {e}", file=sys.stderr)
    return cartas


def _renombrar(fila: dict) -> dict:
    """Los encabezados reales traen espacios, tildes y nombres distintos."""
    equivalencias = {
        "N° carta": "carta",
        "N carta": "carta",
        "Numero": "carta",
        "Fecha carta": "fecha",
        "Empresa": "empresa",
        "RUT": "rut",
        "Tipo": "tipo",
        "Mora dias": "mora",
        "Estado": "estado",
    }
    limpio = {}
    for k, v in fila.items():
        clave = str(k).strip() if k is not None else ""
        limpio[equivalencias.get(clave, clave)] = v
    return limpio


def leer_todo(fuente: Path) -> list[Carta]:
    if fuente.suffix.lower() == ".csv":
        return leer_csv(fuente)
    if fuente.suffix.lower() in {".xlsx", ".xlsm"}:
        return leer_xlsx(fuente)
    raise FilaInvalida(f"formato no soportado: {fuente.name}")
