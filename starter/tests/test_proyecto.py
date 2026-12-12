"""Las pruebas del proyecto. Se escriben ANTES de arreglar un error, nunca despues.

Cubren las tres etapas: normalizacion, clasificacion y cuadre del reporte.
Los cuatro tests marcados [MUTACION] son los que tienen que ponerse en rojo
cuando se corre mutar.py.
"""
from pathlib import Path

import pytest

from clasificar import clasificar, reglas
from contrato import Carta, FilaInvalida, validar
from normas import a_fecha, a_mora

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"


# ── etapa 1: normalizacion ──────────────────────────────────────────────
def test_mora_vacia_es_none_y_no_cero():
    """Vacio = no informado. Cero es cero dias de mora: son cosas distintas."""
    assert a_mora("") is None
    assert a_mora(None) is None
    assert a_mora("0") == 0


def test_mora_no_numerica_levanta_filainvalida():
    with pytest.raises(FilaInvalida):
        a_mora("cuarenta")


def test_fecha_dd_mm_aaaa_es_marzo_no_abril():
    f = a_fecha("04-03-2026")
    assert (f.day, f.month) == (4, 3), f"04-03-2026 se leyo como {f}"  # [MUTACION]
    f2 = a_fecha("2026-03-04")
    assert (f2.day, f2.month) == (4, 3), f"2026-03-04 se leyo como {f2}"


def test_fila_sin_empresa_aborta():
    c = Carta(numero=1171, empresa="", rut="12.345.678-9", tipo="PRS",
              mora_dias=5, estado="Abierta")
    with pytest.raises(FilaInvalida, match="1171.*empresa"):
        validar(c)


# ── etapa 2: clasificacion ──────────────────────────────────────────────
def test_corte_critico_en_el_borde_exacto():
    """[MUTACION] con > en vez de >= este test se pone rojo."""
    corte = reglas()["corte_critico_dias"]
    assert clasificar(corte) == "critico"
    assert clasificar(corte - 1) == "alerta"


def test_corte_alerta_en_el_borde_exacto():
    """[MUTACION] con > en vez de >= este test se pone rojo."""
    corte = reglas()["corte_alerta_dias"]
    assert clasificar(corte) == "alerta"
    assert clasificar(corte - 1) == "ok"


def test_mora_no_informada_no_es_ok():
    """[MUTACION] si 'sin dato' devuelve 'ok', el reporte miente por omision."""
    assert clasificar(None) == "sin dato"


def test_los_cortes_vienen_del_yaml():
    """Un corte escrito a mano en el codigo deja de esta cifra desactualizada."""
    r = reglas()
    assert r["corte_critico_dias"] == 60
    assert r["corte_alerta_dias"] == 30


# ── etapa 3: el cuadre del reporte ──────────────────────────────────────
def test_el_resumen_cuadra_con_el_detalle():
    detalle = DATA / "reporte.csv"
    resumen = DATA / "resumen.txt"
    if not detalle.exists() or not resumen.exists():
        pytest.skip("correr antes: python transformador.py reporte")
    lineas = detalle.read_text(encoding="utf-8").splitlines()
    encabezado = lineas[0].split(";")
    filas = [dict(zip(encabezado, l.split(";"))) for l in lineas[1:] if l.strip()]
    criticas = sum(1 for f in filas if f.get("nivel") == "critico")
    assert f"criticas: {criticas}" in resumen.read_text(encoding="utf-8"), (
        f"el detalle tiene {criticas} criticas y el resumen dice otra cosa")


def test_ninguna_fila_queda_sin_nivel():
    detalle = DATA / "reporte.csv"
    if not detalle.exists():
        pytest.skip("correr antes: python transformador.py reporte")
    for linea in detalle.read_text(encoding="utf-8").splitlines()[1:]:
        assert linea.split(";")[6].strip(), f"fila sin nivel: {linea}"
