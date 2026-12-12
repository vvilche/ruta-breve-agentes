"""contrato.py — el spec del transformador, en codigo.

Nada de este archivo lee datos: solo declara que es valido.
Este archivo viene resuelto como punto de partida: es la respuesta de la clase 2.
"""
from dataclasses import dataclass

TIPOS_VALIDOS = {"PRS", "SSCC", "PMU", "SCADA"}


@dataclass(frozen=True)
class Carta:
    numero: int
    empresa: str
    rut: str
    tipo: str          # uno de TIPOS_VALIDOS
    mora_dias: int | None   # None = la fuente no informa la mora
    estado: str


class FilaInvalida(ValueError):
    """La fuente trae una fila que no se puede normalizar."""


def validar(c: Carta) -> None:
    """Levanta FilaInvalida si la carta no cumple el contrato."""
    if not c.empresa.strip():
        raise FilaInvalida(f"carta {c.numero}: empresa vacia")
    if c.tipo not in TIPOS_VALIDOS:
        raise FilaInvalida(f"carta {c.numero}: tipo desconocido {c.tipo!r}")
    if c.mora_dias is not None and c.mora_dias < 0:
        raise FilaInvalida(f"carta {c.numero}: mora negativa")
