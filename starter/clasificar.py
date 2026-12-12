"""clasificar.py — nivel de mora segun los cortes del YAML.

Ningun corte vive escrito en este archivo: el origen es data/reglas.yaml.
"""
from functools import lru_cache
from pathlib import Path

import yaml

REGLAS = Path(__file__).resolve().parent / "data" / "reglas.yaml"


@lru_cache(maxsize=1)
def reglas() -> dict:
    return yaml.safe_load(REGLAS.read_text(encoding="utf-8"))


def clasificar(mora_dias: int | None) -> str:
    """Nivel de mora.

    None significa NO INFORMADO: no es lo mismo que cero dias de mora.
    """
    if mora_dias is None:
        return "sin dato"
    r = reglas()
    if mora_dias >= r["corte_critico_dias"]:
        return "critico"
    if mora_dias >= r["corte_alerta_dias"]:
        return "alerta"
    return "ok"


def severidad_por_tipo(tipo: str) -> int:
    """1 a 3, del YAML. Un tipo sin criticidad declarada es un error del YAML."""
    r = reglas()
    if tipo not in r["criticidad_tipo"]:
        raise ValueError(f"tipo sin criticidad en reglas.yaml: {tipo!r}")
    return r["criticidad_tipo"][tipo]
