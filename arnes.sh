#!/usr/bin/env bash
# Regenera, sincroniza en docs/ y verifica el curso. Un solo comando, todo o nada.
set -euo pipefail
PY="${PY:-python3}"
$PY gen_curso.py
$PY sincronizar_docs.py
$PY verificar_sitio.py
$PY revisar_texto.py site
echo "listo: docs/ sincronizado y verificado. Falta commit + push para publicar."
