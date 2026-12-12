#!/usr/bin/env python3
"""
gen_curso.py — genera el sitio del curso desde CONTENIDO.py.

Un solo origen de verdad: CONTENIDO. Toda la maqueta (CSS, nav, quiz, bloques de
codigo, tests) sale de aca. Re-correr despues de cambiar CONTENIDO.py.

Determinista: cero tokens de LLM, cero llamadas de red.
Las respuestas correctas se asignan con cuota fija (no al azar) para que ninguna
letra concentre las correctas y marcar siempre la misma opcion no apruebe.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from CONTENIDO import SITIO, MODULOS

RAIZ = Path(__file__).resolve().parent
SALIDA = RAIZ / "site"

PALETA = {
    "ok": ("#1b7f4e", "#e7f6ee"),
    "no": ("#b3261e", "#fdecea"),
    "ojo": ("#8a5a00", "#fdf3d8"),
    "info": ("#1d4e89", "#e8f0fa"),
}


# ───────────────────────── quiz ─────────────────────────
def asignar_posiciones(modulos) -> None:
    """No reordena: CONTENIDO.py ya trae la posicion final de cada correcta.

    La cuota exacta por modulo (ninguna letra >35%) se aplico una vez con
    _rebalancear.py y quedo escrita en el contenido. Reordenar aca al azar
    romperia esa cuota: el generador solo obedece.
    """
    for m in modulos:
        for q in m["quiz"]:
            n = len(q["opciones"])
            if not 0 <= q["correcta"] < n:
                raise ValueError(f"m{m['n']}: indice correcto fuera de rango en {q['pregunta'][:40]!r}")


def hash_seguro(texto: str) -> int:
    return sum(ord(c) for c in texto)


def render_quiz(qs, mid) -> str:
    partes = [f'<div class="quiz" data-modulo="{mid}">']
    for i, q in enumerate(qs, 1):
        partes.append(f'<div class="preg" data-correcta="{q["correcta"]}" data-exp="{html.escape(q["explica"], quote=True)}">')
        partes.append(f'<p class="ptexto"><b>{i}.</b> {html.escape(q["pregunta"])}</p>')
        for j, o in enumerate(q["opciones"]):
            letra = "ABCD"[j]
            partes.append(
                f'<label class="op"><input type="radio" name="{mid}-{i}" value="{j}">'
                f'<span class="letra">{letra}</span>{html.escape(o)}</label>'
            )
        partes.append('<p class="fb"></p></div>')
    partes.append(f'<button class="corregir" data-modulo="{mid}">Corregir</button>'
                  f'<p class="resultado" data-modulo="{mid}"></p></div>')
    return "\n".join(partes)


# ───────────────────────── bloques de contenido ─────────────────────────
def render_bloque(b, mid) -> str:
    tipo = b[0]
    if tipo == "p":
        return f"<p>{b[1]}</p>"
    if tipo == "h":
        return f'<h3 id="{html.escape(b[1].lower().replace(" ", "-"), quote=True)}">{b[1]}</h3>'
    if tipo == "ul":
        items = "".join(f"<li>{i}</li>" for i in b[1])
        return f"<ul>{items}</ul>"
    if tipo == "ol":
        items = "".join(f"<li>{i}</li>" for i in b[1])
        return f"<ol>{items}</ol>"
    if tipo == "nota":
        etiqueta, texto, nivel = b[1], b[2], (b[3] if len(b) > 3 else "info")
        return f'<div class="caja caja-{nivel}"><b>{etiqueta}</b> {texto}</div>'
    if tipo == "tabla":
        cab, filas = b[1], b[2]
        th = "".join(f"<th>{c}</th>" for c in cab)
        trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas)
        return f'<div class="tabla-wrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'
    if tipo == "codigo":
        titulo, lenguaje, codigo, nota = b[1], b[2], b[3], (b[4] if len(b) > 4 else "")
        nota_html = f'<p class="pie-codigo">{nota}</p>' if nota else ""
        return (
            f'<figure class="codeblock"><figcaption><span>{titulo}</span>'
            f'<span class="lang">{lenguaje}</span>'
            f'<button class="copiar" type="button">copiar</button></figcaption>'
            f'<pre><code>{html.escape(codigo)}</code></pre>{nota_html}</figure>'
        )
    if tipo == "ejercicio":
        titulo, badge, cuerpo = b[1], b[2], b[3]
        return (
            f'<div class="ejercicio"><div class="cab"><span class="badge badge-{badge.lower()}">{badge}</span>'
            f'<b>{titulo}</b></div>{cuerpo}</div>'
        )
    if tipo == "salida":
        texto = b[1]
        return f'<div class="salida"><b>Salida esperada</b><pre>{html.escape(texto)}</pre></div>'
    if tipo == "verificar":
        texto = b[1]
        return f'<div class="verificar"><b>Como se verifica</b>{texto}</div>'
    raise ValueError(f"tipo de bloque desconocido: {tipo}")


# ───────────────────────── plantillas ─────────────────────────
def nav(modulos, actual=None) -> str:
    items = []
    for m in modulos:
        clase = "nav-item activo" if actual == m["n"] else "nav-item"
        items.append(f'<a class="{clase}" href="m{m["n"]}.html"><span class="num">{m["n"]:02d}</span>'
                     f'{html.escape(m["titulo"])}</a>')
    return ('<nav class="lateral"><a class="marca" href="index.html">Ruta breve<br><small>'
            'Dirigir agentes, enterarse cuando fallan</small></a>'
            + "".join(items)
            + '<a class="nav-item volver" href="index.html">&larr; Indice</a></nav>')


def pagina(titulo, cuerpo, modulos, actual) -> str:
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titulo)}</title>
<link rel="stylesheet" href="curso.css">
</head>
<body>
{nav(modulos, actual)}
<main>
{cuerpo}
</main>
<script src="curso.js"></script>
</body>
</html>
"""


def pagina_modulo(m) -> str:
    bloques = "\n".join(render_bloque(b, m["n"]) for b in m["cuerpo"])
    anterior = next((x for x in MODULOS if x["n"] == m["n"] - 1), None)
    siguiente = next((x for x in MODULOS if x["n"] == m["n"] + 1), None)
    pie = '<div class="pie-nav">'
    if anterior:
        pie += f'<a href="m{anterior["n"]}.html">&larr; {html.escape(anterior["titulo"])}</a>'
    if siguiente:
        pie += f'<a class="der" href="m{siguiente["n"]}.html">{html.escape(siguiente["titulo"])} &rarr;</a>'
    pie += "</div>"
    cuerpo = f"""
<header class="cab">
  <p class="kicker">{html.escape(m["kicker"])}</p>
  <h1>{html.escape(m["titulo"])}</h1>
  <p class="meta">&asymp; {m["minutos"]} min &middot; {len(m["quiz"])} preguntas</p>
  <p class="lead">{m["resumen"]}</p>
</header>
{bloques}
<section class="evaluacion">
  <h2>Comprobacion</h2>
  {render_quiz(m["quiz"], f"m{m['n']}")}
</section>
{pie}
"""
    return pagina(f"{m['n']:02d} - {m['titulo']}", cuerpo, MODULOS, m["n"])


def pagina_indice() -> str:
    filas = []
    for m in MODULOS:
        filas.append(
            f'<a class="tarjeta" href="m{m["n"]}.html">'
            f'<span class="num">{m["n"]:02d}</span>'
            f'<span class="cuerpo"><b>{html.escape(m["titulo"])}</b>'
            f'<span class="desc">{m["resumen"]}</span>'
            f'<span class="min">{m["minutos"]} min</span></span></a>'
        )
    cuerpo = f"""
<header class="cab portada">
  <p class="kicker">{html.escape(SITIO["kicker"])}</p>
  <h1>{html.escape(SITIO["titulo"])}</h1>
  <p class="lead">{SITIO["intro"]}</p>
</header>
<div class="caja caja-info"><b>Antes de empezar.</b> {SITIO["requisitos"]}</div>
<div class="caja caja-ojo"><b>La regla de la casa.</b> {SITIO["regla"]}</div>
<h2>Modulos</h2>
<div class="tarjetas">{"".join(filas)}</div>
<h2>El proyecto del curso</h2>
{SITIO["proyecto_html"]}
<h2>Como se aprueba</h2>
{SITIO["aprueba_html"]}
<footer class="pie">
  <p>Curso publicado con GitHub Pages. Los datos de ejemplo son ficticios:
  empresas, RUT, correos y cartas fueron inventados para el ejercicio.</p>
  <p>Fechas incompatibles entre fuentes son parte del ejercicio, no un error del material.</p>
</footer>
"""
    return pagina(SITIO["titulo"], cuerpo, MODULOS, None)


CSS = """
:root{
  --bg:#ffffff; --card:#f7f9fc; --border:#e2e8f0; --text:#16202b;
  --muted:#5b6b7c; --accent:#1d4e89; --accent2:#e8f0fa;
  --mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
body{margin:0;font-family:var(--sans);color:var(--text);background:var(--bg);
  display:grid;grid-template-columns:290px 1fr;min-height:100vh;line-height:1.62;font-size:16.5px}
.lateral{position:sticky;top:0;height:100vh;overflow-y:auto;background:#0f1722;color:#cfd8e3;
  padding:22px 16px;display:flex;flex-direction:column;gap:4px}
.marca{display:block;color:#fff;text-decoration:none;font-size:15px;padding:0 8px 16px;
  border-bottom:1px solid #24303f;margin-bottom:12px;letter-spacing:.02em}
.marca small{color:#7d8ea3;font-size:11.5px;line-height:1.35;display:block;margin-top:4px}
.nav-item{display:flex;gap:10px;align-items:flex-start;color:#cfd8e3;text-decoration:none;
  padding:8px 10px;border-radius:7px;font-size:14px;line-height:1.35}
.nav-item:hover{background:#1a2531;color:#fff}
.nav-item.activo{background:var(--accent);color:#fff}
.nav-item .num{font-family:var(--mono);font-size:12px;opacity:.7;padding-top:2px}
.nav-item.volver{margin-top:auto;font-size:13px;color:#7d8ea3}
main{max-width:860px;padding:44px 48px 90px;margin:0 auto;width:100%}
h1{font-size:31px;line-height:1.2;margin:.2em 0 .35em;letter-spacing:-.01em}
h2{font-size:21px;margin:2em 0 .6em;padding-bottom:.25em;border-bottom:1px solid var(--border)}
h3{font-size:17px;margin:1.7em 0 .4em;color:#0f2b4c}
.kicker{font-family:var(--mono);font-size:12px;text-transform:uppercase;letter-spacing:.12em;
  color:var(--muted);margin:0}
.cab{border-bottom:2px solid var(--border);padding-bottom:20px;margin-bottom:26px}
.lead{font-size:18px;color:#33465a;margin:.4em 0 0}
.meta{font-family:var(--mono);font-size:12.5px;color:var(--muted);margin:.3em 0}
p{margin:.7em 0}
a{color:var(--accent)}
code{font-family:var(--mono);font-size:.9em;background:#eef2f7;padding:1px 5px;border-radius:4px}
figure.codeblock{margin:1.3em 0;border:1px solid var(--border);border-radius:9px;overflow:hidden;background:#0f1722}
figure.codeblock figcaption{display:flex;justify-content:space-between;align-items:center;gap:12px;
  padding:9px 14px;background:#16212e;color:#a9bccc;font-size:12.5px;font-family:var(--mono)}
figure.codeblock figcaption .lang{color:#5f7b94;text-transform:uppercase;letter-spacing:.08em;font-size:11px}
figure.codeblock figcaption .copiar{margin-left:auto;background:#22303f;color:#cfd8e3;border:1px solid #2f3f52;
  border-radius:5px;font-family:var(--mono);font-size:11.5px;padding:3px 9px;cursor:pointer}
figure.codeblock figcaption .copiar:hover{background:#2c3d4f;color:#fff}
figure.codeblock pre{margin:0;padding:15px 16px;overflow-x:auto;color:#e3ecf5;font-size:13.5px;line-height:1.55}
figure.codeblock code{background:none;padding:0;font-size:inherit}
.pie-codigo{padding:9px 16px;background:#131e2a;color:#8ba1b6;font-size:12.5px;margin:0;border-top:1px solid #1f2c3b}
.caja{border-left:4px solid;border-radius:6px;padding:12px 15px;margin:1.3em 0;font-size:15.5px}
.caja-info{background:#e8f0fa;border-color:#1d4e89}
.caja-ok{background:#e7f6ee;border-color:#1b7f4e}
.caja-no{background:#fdecea;border-color:#b3261e}
.caja-ojo{background:#fdf3d8;border-color:#8a5a00}
.ejercicio{border:1px solid #cdd8e4;border-radius:9px;padding:16px 18px;margin:1.5em 0;background:#fbfcfe}
.ejercicio .cab{display:flex;gap:10px;align-items:center;border:none;margin:0 0 .5em;padding:0}
.badge{font-family:var(--mono);font-size:11px;text-transform:uppercase;letter-spacing:.08em;
  padding:2px 8px;border-radius:999px;background:#dfe7f1;color:#2b3d52}
.badge-metido{background:#fdecea;color:#8f1e17}
.salida{border:1px solid var(--border);border-radius:8px;padding:10px 14px;margin:.9em 0;background:#f4f7fa}
.salida b{display:block;font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin-bottom:4px}
.salida pre{margin:0;font-family:var(--mono);font-size:13px;overflow-x:auto;color:#16202b}
.verificar{border:1px dashed #b9c6d6;border-radius:8px;padding:11px 14px;margin:1em 0;font-size:15px;background:#fcfdfe}
.verificar b{display:block;font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin-bottom:3px}
.tabla-wrap{overflow-x:auto;margin:1.2em 0}
table{border-collapse:collapse;width:100%;font-size:14.5px}
th,td{border:1px solid var(--border);padding:8px 11px;text-align:left;vertical-align:top}
th{background:#eef3f9;font-weight:600;font-size:13.5px}
tbody tr:nth-child(even){background:#fafcfe}
.tarjetas{display:grid;grid-template-columns:1fr;gap:10px;margin:1em 0 1.6em}
.tarjeta{display:flex;gap:14px;border:1px solid var(--border);border-radius:9px;padding:14px 16px;
  text-decoration:none;color:inherit;background:var(--card);transition:border-color .15s,transform .1s}
.tarjeta:hover{border-color:var(--accent);transform:translateX(2px)}
.tarjeta .num{font-family:var(--mono);font-size:13px;color:#8fa2b6;padding-top:3px}
.tarjeta .cuerpo{display:flex;flex-direction:column;gap:3px}
.tarjeta .desc{font-size:14.5px;color:#54677a}
.tarjeta .min{font-family:var(--mono);font-size:11.5px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}
.quiz{border:1px solid var(--border);border-radius:10px;padding:6px 20px 18px;background:var(--card)}
.preg{padding:14px 0;border-bottom:1px solid var(--border)}
.preg:last-of-type{border-bottom:none}
.ptexto{margin:.2em 0 .6em;font-size:16px}
.op{display:flex;gap:10px;align-items:flex-start;padding:7px 10px;border:1px solid transparent;
  border-radius:7px;cursor:pointer;font-size:15.5px;background:#fff;margin:5px 0}
.op:hover{border-color:#c3d2e2}
.letra{font-family:var(--mono);font-size:12.5px;color:var(--muted);padding-top:2px;min-width:16px}
.op.mal{border-color:#e2a9a3;background:#fdecea}
.op.bien{border-color:#9fd4b6;background:#e7f6ee}
.fb{font-size:14.5px;margin:.4em 0 0;display:none;padding:9px 12px;border-radius:7px}
.fb.mostrar{display:block}
.fb.ok{background:#e7f6ee;color:#12573a}
.fb.no{background:#fdecea;color:#8f1e17}
.corregir{margin-top:16px;background:var(--accent);color:#fff;border:none;border-radius:7px;
  padding:10px 22px;font-size:15px;cursor:pointer;font-family:inherit}
.corregir:hover{background:#173e6e}
.resultado{font-weight:600;margin:.8em 0 0}
.pie-nav{display:flex;justify-content:space-between;gap:20px;margin-top:3em;padding-top:1.4em;
  border-top:1px solid var(--border);font-size:14.5px}
.pie-nav .der{text-align:right;margin-left:auto}
.pie{color:var(--muted);font-size:13px;margin-top:3em;border-top:1px solid var(--border);padding-top:1.2em}
a:focus-visible,button:focus-visible{outline:3px solid #9db9d8;outline-offset:2px}
@media(max-width:900px){
  body{grid-template-columns:1fr}
  .lateral{position:static;height:auto;flex-direction:row;flex-wrap:wrap;gap:6px}
  .marca{width:100%;border:none;margin:0;padding:0 0 8px}
  .nav-item{font-size:13px}
  main{padding:26px 20px 60px}
  h1{font-size:26px}
}
"""

JS = """
(function(){
  // copiar codigo
  document.querySelectorAll('figure.codeblock .copiar').forEach(function(btn){
    btn.addEventListener('click', function(){
      var code = btn.closest('figure').querySelector('code').innerText;
      navigator.clipboard.writeText(code).then(function(){
        var t = btn.textContent; btn.textContent = 'copiado'; setTimeout(function(){btn.textContent = t;},1200);
      });
    });
  });

  // corregir quiz
  document.querySelectorAll('button.corregir').forEach(function(btn){
    btn.addEventListener('click', function(){
      var mid = btn.dataset.modulo;
      var quiz = btn.closest('.quiz');
      var preguntas = quiz.querySelectorAll('.preg');
      var bien = 0, sinResponder = 0;
      preguntas.forEach(function(p){
        var correcta = parseInt(p.dataset.correcta, 10);
        var marcada = p.querySelector('input:checked');
        var fb = p.querySelector('.fb');
        p.querySelectorAll('.op').forEach(function(op){ op.classList.remove('bien','mal'); });
        if(!marcada){ sinResponder++; }
        p.querySelectorAll('.op').forEach(function(op, idx){
          if(idx === correcta) op.classList.add('bien');
          if(marcada && parseInt(marcada.value,10) === idx && idx !== correcta) op.classList.add('mal');
        });
        if(marcada && parseInt(marcada.value,10) === correcta){ bien++; }
        fb.className = 'fb mostrar ' + ((marcada && parseInt(marcada.value,10) === correcta) ? 'ok' : 'no');
        fb.innerHTML = '<b>' + (marcada && parseInt(marcada.value,10) === correcta ? 'Correcto.' : 'No era esa.') + '</b> ' + p.dataset.exp;
      });
      var total = preguntas.length;
      var res = quiz.querySelector('.resultado');
      var pct = Math.round(100*bien/total);
      var msg = 'Resultado: ' + bien + ' de ' + total + ' (' + pct + '%).';
      if(sinResponder) msg += ' ' + sinResponder + ' sin responder.';
      msg += pct >= 70 ? ' Aprobado.' : ' Repasa lo explicado arriba antes de seguir.';
      res.textContent = msg;
      var clave = 'ruta-breve-progreso';
      var prog = JSON.parse(localStorage.getItem(clave) || '{}');
      prog[mid] = {bien: bien, total: total, pct: pct};
      localStorage.setItem(clave, JSON.stringify(prog));
    });
  });
})();
"""


def main() -> int:
    asignar_posiciones(MODULOS)
    SALIDA.mkdir(exist_ok=True)
    (SALIDA / "curso.css").write_text(CSS, encoding="utf-8")
    (SALIDA / "curso.js").write_text(JS, encoding="utf-8")
    (SALIDA / ".nojekyll").write_text("", encoding="utf-8")
    (SALIDA / "index.html").write_text(pagina_indice(), encoding="utf-8")
    for m in MODULOS:
        (SALIDA / f"m{m['n']}.html").write_text(pagina_modulo(m), encoding="utf-8")
    total_q = sum(len(m["quiz"]) for m in MODULOS)
    print(f"generado: index + {len(MODULOS)} modulos, {total_q} preguntas -> {SALIDA}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
