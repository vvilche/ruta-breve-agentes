"""Sincroniza site/ -> docs/ y verifica que sean identicos.

Por que existe: GitHub Pages solo publica desde `/` o `/docs`. El generador escribe
en site/ y la carpeta publicada es docs/. Sin este paso, se regenera el curso, el
build pasa, y el sitio publicado sigue mostrando el contenido anterior — que es
exactamente el fallo mas caro de este repo: parece publicado y no lo esta.
"""
from __future__ import annotations

import filecmp
import hashlib
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SITE = RAIZ / "site"
DOCS = RAIZ / "docs"


def hash_dir(d: Path) -> dict[str, str]:
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in d.glob("*") if p.is_file()}


def main() -> int:
    if not SITE.exists():
        print("no existe site/: correr primero gen_curso.py")
        return 1
    DOCS.mkdir(exist_ok=True)
    copiados = 0
    for p in SITE.iterdir():
        if p.is_file():
            destino = DOCS / p.name
            if not destino.exists() or not filecmp.cmp(p, destino, shallow=False):
                shutil.copy2(p, destino)
                copiados += 1
    # nada en docs/ que no exista en site/
    sobrantes = [p.name for p in DOCS.glob("*") if p.is_file() and not (SITE / p.name).exists()]
    for nombre in sobrantes:
        (DOCS / nombre).unlink()

    a, b = hash_dir(SITE), hash_dir(DOCS)
    if a != b:
        print("FALLO: site/ y docs/ no coinciden tras sincronizar")
        for k in sorted(set(a) | set(b)):
            if a.get(k) != b.get(k):
                print(f"  difiere: {k}")
        return 1
    print(f"docs/ sincronizado con site/ ({copiados} archivos copiados, {len(a)} archivos, hashes iguales)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
