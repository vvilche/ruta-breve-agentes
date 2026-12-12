# Ruta breve — Dirigir agentes, enterarse cuando fallan

Curso corto para quien ya sabe **qué hacer** con un agente y quiere dejar de depender de
que el agente le avise cuando se equivocó. No enseña Python de cero: enseña a especificar,
romper, verificar y leer código.

**Sitio del curso:** https://vvilche.github.io/ruta-breve-agentes/

## Qué hay aquí

| Carpeta / archivo | Qué es |
|---|---|
| `site/` | el curso publicado (8 clases + índice). No editar a mano: lo genera `gen_curso.py` |
| `CONTENIDO.py` | **el único origen de verdad** del texto del curso |
| `gen_curso.py` | genera `site/` desde `CONTENIDO.py`. Cero tokens de LLM, cero red |
| `verificar_sitio.py` | verificación estática: distribución de respuestas, controles del quiz, estructura |
| `datos/` | datos de práctica (ficticios): CSV semicolon, XLSX de dos hojas, YAML de reglas |
| `starter/` | el proyecto resuelto: código, pruebas y mutador. Todo corre de punta a punta |

## Correr el curso en local

```bash
python3 gen_curso.py          # regenera site/
python3 sincronizar_docs.py   # site/ -> docs/ (lo que GitHub Pages publica)
python3 verificar_sitio.py    # "TODO BIEN": respuestas, controles, estructura
python3 revisar_texto.py site # sin palabras partidas ni voseo
open docs/index.html
```

Cambiar el curso = editar `CONTENIDO.py` y re-correr. **Nunca editar `docs/*.html` ni
`site/*.html`: el generador los pisa.**

Ojo: GitHub Pages solo publica desde `/` o `/docs`. El generador escribe en `site/` y la
carpeta publicada es `docs/`. Si se saltea `sincronizar_docs.py`, el build de Pages da
"built" y el sitio sigue mostrando el contenido anterior. Ese fallo no se ve en el repo:
se ve en la URL.

## Correr el proyecto (starter)

Necesita Python 3.10+, `pytest`, `openpyxl` y `pyyaml`.

```bash
cd starter
python transformador.py normalizar    # 7 cartas del CSV + 7 del XLSX, una descartada
python transformador.py reporte       # exit 0 -> data/reporte.csv + data/resumen.txt
python -m pytest -q                   # 10 pruebas en verde
python mutar.py                       # mutaciones que sobrevivieron: 0
```

### Los exit codes son parte del contrato

| Código | Significa |
|---|---|
| 0 | todo bien |
| 1 | bug (excepción inesperada) |
| 2 | datos inválidos: la fuente no cumple el contrato |
| 3 | el resultado no pasa la evaluación |

## Qué se aprende, en orden

1. Saber qué hacer no basta — el criterio de éxito se escribe antes de pedir.
2. Un spec que se puede verificar — el tipo como contrato, la verificación como función.
3. Romper a propósito — pruebas que fallan y mutaciones que comprueban que fallan.
4. Leer el código cuando la prueba no alcanza — conteos por eslabón y depurador.
5. Estilo que el agente escribe bien — comprensiones, `dict.get`, vacíos, fechas, rutas.
6. Evaluar un resultado de agente — determinístico primero, juicio al final.
7. El proyecto — transformador de cartas, tres etapas con su prueba.
8. El examen de salida — planear sin IA, construir con IA, modificar sin IA.

## Cómo se aprueba

El proyecto corriendo con un comando, una prueba que **falla** cuando se rompe el código
a propósito (se ve el rojo), un informe de una página con el error encontrado y cómo se
detectó, y la explicación del diseño en cinco minutos sin abrir el código.

## Aviso sobre los datos

Empresas, RUT, correos y cartas de `datos/` son ficticios. Los formatos imitan los reales
(semicolon, decimal con coma, XLSX multihhoja, fecha en dos formatos). Una contradicción
entre fuentes es parte del ejercicio, no un error del material.

## Licencia

MIT.
