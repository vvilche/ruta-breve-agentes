"""mutar.py — rompe el codigo a proposito y comprueba que las pruebas se enteran.

Una mutacion que sobrevive significa que hay una regla del negocio que la suite no
comprueba. Cada sobreviviente es un test que falta.

Uso:  python mutar.py            (desde la raiz del proyecto)
Exit: 0 si todas mueren, 1 si alguna sobrevive o no se pudo aplicar.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent

# (archivo, texto original, texto mutado, etiqueta)
MUTACIONES = [
    ("clasificar.py",
     "if mora_dias >= r[\"corte_critico_dias\"]:",
     "if mora_dias > r[\"corte_critico_dias\"]:",
     "corte critico >= -> >"),
    ("clasificar.py",
     "if mora_dias >= r[\"corte_alerta_dias\"]:",
     "if mora_dias > r[\"corte_alerta_dias\"]:",
     "corte alerta >= -> >"),
    ("clasificar.py",
     'return "sin dato"',
     'return "ok"',
     "no informado -> ok"),
    ("contrato.py",
     "if not c.empresa.strip():",
     "if False:",
     "empresa vacia no valida"),
    ("normas.py",
     'FORMATOS_FECHA = ("%d-%m-%Y", "%Y-%m-%d", "%d/%m/%Y")',
     'FORMATOS_FECHA = ("%m-%d-%Y", "%Y-%m-%d", "%d/%m/%Y")',
     "fecha dd-mm leida como mm-dd"),
]


def correr_tests() -> tuple[bool, str]:
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "--no-header", "-p", "no:cacheprovider",
                        "-o", "cache_dir=/tmp/mutar_pytest_cache"],
                       cwd=RAIZ, capture_output=True, text=True)
    return r.returncode == 0, r.stdout + r.stderr


def limpiar_pycache(raiz: Path) -> None:
    """Sin esto el mutador miente: el .pyc del codigo mutado queda y las pruebas
    corren con el codigo anterior. Medido: una mutacion real de fecha reportada
    como detectada por un .pyc huerfano."""
    import shutil
    for p in list(raiz.rglob("__pycache__")):
        shutil.rmtree(p, ignore_errors=True)


def main() -> int:
    sobrevivientes = 0
    limpiar_pycache(RAIZ)
    for archivo, viejo, nuevo, etiqueta in MUTACIONES:
        ruta = RAIZ / archivo
        original = ruta.read_text(encoding="utf-8")
        if viejo not in original:
            print(f"{etiqueta:32s} -> NO APLICADA (no encontre el ancla en {archivo})")
            sobrevivientes += 1
            continue
        try:
            ruta.write_text(original.replace(viejo, nuevo, 1), encoding="utf-8")
            limpiar_pycache(RAIZ)                 # el .pyc viejo miente
            paso, salida = correr_tests()
        finally:
            ruta.write_text(original, encoding="utf-8")   # deshacer SIEMPRE
        limpiar_pycache(RAIZ)

        if paso:
            print(f"{etiqueta:32s} -> SOBREVIVIO (la suite no comprueba esa regla)")
            sobrevivientes += 1
        else:
            print(f"{etiqueta:32s} -> detectada")

    print(f"\nmutaciones que sobrevivieron: {sobrevivientes}")
    return 1 if sobrevivientes else 0


if __name__ == "__main__":
    raise SystemExit(main())
