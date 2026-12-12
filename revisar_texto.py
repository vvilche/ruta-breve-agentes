"""Guarda de ortografia para el curso: detecta palabras partidas o residuales que no
son espanol (efectos de correctores automaticos: 'multih noja', 'ho ja', etc.) y
modos verbales rioplatenses (voseo) que no van en material de Victor.

Uso:  python revisar_texto.py site/
Exit: 0 si limpio, 1 si encuentra algo.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

# Fragmentos que nunca deberian aparecer en un texto en espanol bien escrito
FRAGMENTOS = [
    r"\bmultih\b", r"\bnoja\b", r"\bho\b", r"\bapre\b", r"\bpensa\b",
    r"\btenés\b", r"\bhacé\b", r"\bpodés\b", r"\bquerés\b", r"\bsabés\b",
    r"\bdebés\b", r"\bmirá\b", r"\bponé\b", r"\busá\b", r"\bbuscá\b",
    r"\btenes\b(?!\.)", r"\bpodes\b",
    # ingles residual
    r"\bthe\b", r"\bfeature\b", r"\bbuild\b(?!\w)",
]


def texto_visible(html_txt: str) -> str:
    # quitar bloques de codigo (el codigo puede tener terminos en ingles legitimas)
    html_txt = re.sub(r"<pre>.*?</pre>", " ", html_txt, flags=re.S)
    html_txt = re.sub(r"<script.*?</script>", " ", html_txt, flags=re.S)
    html_txt = re.sub(r"<style.*?</style>", " ", html_txt, flags=re.S)
    html_txt = re.sub(r"<[^>]+>", " ", html_txt)
    return html.unescape(html_txt)


def main(argv: list[str]) -> int:
    raiz = Path(argv[1] if len(argv) > 1 else "site")
    hallazgos = []
    for p in sorted(raiz.glob("*.html")):
        t = texto_visible(p.read_text(encoding="utf-8"))
        for patron in FRAGMENTOS:
            for m in re.finditer(patron, t, flags=re.I):
                ctx = t[max(0, m.start() - 40): m.end() + 40].replace("\n", " ")
                hallazgos.append(f"{p.name}: {m.group(0)!r} en «{ctx.strip()}»")
    if hallazgos:
        print(f"{len(hallazgos)} hallazgo(s):")
        for h in hallazgos:
            print(" -", h)
        return 1
    print("texto limpio: sin fragmentos partidos ni voseo")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
