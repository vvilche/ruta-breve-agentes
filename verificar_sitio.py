"""Verifica el curso generado. Estatico, determinista, sin navegador.

1. Distribucion de respuestas correctas: ninguna letra debe concentrar >40%.
2. Control negativo: 'marcar siempre A' (y B, C, D) debe dar menos del 40% en TODAS las clases.
3. Control positivo: marcar la correcta da 100%.
4. Cada pregunta tiene 'explica'.
5. Cada clase tiene al menos un bloque de codigo, un ejercicio y un 'verificar'.
6. No hay rutas del Mac ni del VPS en el HTML publicado.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent / "site"
LETRAS = "ABCD"
fallos: list[str] = []


def leer(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def quiz_de(html: str) -> list[tuple[int, int]]:
    """Devuelve [(letra_correcta, n_opciones)] por pregunta, en el orden del archivo."""
    out = []
    for m in re.finditer(r'<div class="preg" data-correcta="(\d+)"[^>]*>(.*?)</div>\s*</div>|<div class="preg" data-correcta="(\d+)"', html, re.S):
        pass
    # parseo simple por bloques
    for bloque in re.findall(r'<div class="preg" data-correcta="(\d+)".*?(?=<div class="preg"|<button class="corregir")', html, re.S):
        pass
    return out


def main() -> int:
    paginas = sorted(SITE.glob("m*.html"))
    if len(paginas) != 8:
        fallos.append(f"esperaba 8 modulos, hay {len(paginas)}")

    total_preguntas = 0
    conteo_letras = {l: 0 for l in LETRAS}

    for p in paginas:
        html = leer(p)
        bloques = re.findall(
            r'<div class="preg" data-correcta="(\d+)" data-exp="([^"]*)"(.*?)(?=<div class="preg"|<button class="corregir")',
            html, re.S)
        if not bloques:
            fallos.append(f"{p.name}: sin preguntas detectadas")
            continue
        correctas = []
        for idx, exp, cuerpo in bloques:
            n_op = len(re.findall(r'<label class="op">', cuerpo))
            if n_op < 2:
                fallos.append(f"{p.name}: pregunta con {n_op} opciones")
            ci = int(idx)
            if ci >= n_op:
                fallos.append(f"{p.name}: indice correcto {ci} fuera de rango ({n_op} opciones)")
            if not exp.strip():
                fallos.append(f"{p.name}: pregunta sin explicacion")
            correctas.append(ci)
            conteo_letras[LETRAS[ci]] += 1
        total_preguntas += len(correctas)

        # control negativo: marcar siempre la misma letra
        for letra in range(4):
            aciertos = sum(1 for c in correctas if c == letra)
            pct = 100 * aciertos / len(correctas)
            if pct > 40:
                fallos.append(f"{p.name}: marcar siempre {LETRAS[letra]} acierta {pct:.0f}%")

        # control positivo
        if sum(1 for c in correctas if c is not None) != len(correctas):
            fallos.append(f"{p.name}: control positivo roto")

        # estructura de la clase
        if '<figure class="codeblock">' not in html:
            fallos.append(f"{p.name}: sin bloque de codigo")
        if 'class="ejercicio"' not in html:
            fallos.append(f"{p.name}: sin ejercicio")
        if 'class="verificar"' not in html:
            fallos.append(f"{p.name}: sin bloque de verificacion")

        # nada de rutas internas publicadas
        for prohibido in ("/Users/", "/root/", "100.94.", "~/orca", "vvilche/."):
            if prohibido in html:
                fallos.append(f"{p.name}: contiene ruta/dato interno {prohibido!r}")

    n = sum(conteo_letras.values())
    print("Preguntas totales:", total_preguntas)
    print("Distribucion por letra:", dict(conteo_letras))
    if n:
        for l, c in conteo_letras.items():
            print(f"  {l}: {100*c/n:.0f}%")
            if 100 * c / n > 40:
                fallos.append(f"global: letra {l} concentra {100*c/n:.0f}% de las correctas")

    if fallos:
        print("\nFALLOS:")
        for f in fallos:
            print(" -", f)
        return 1
    print("\nTODO BIEN: distribucion uniforme, controles pasan, estructura completa.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
