# -*- coding: utf-8 -*-
"""
CONTENIDO.py — el unico origen de verdad del curso.

Para cambiar el curso se edita este archivo y se corre `python3 gen_curso.py`.
Nada de editar los HTML: el generador los pisa.
"""

SITIO = {
    "kicker": "Ruta breve · curso autocontenido",
    "titulo": "Dirigir agentes, enterarse cuando fallan",
    "intro": (
        "Un curso corto para quien ya sabe QUE hacer con un agente y quiere dejar de depender "
        "de que el agente le avise cuando se equivoco. No ensena Python de cero: ensena a "
        "especificar, romper, verificar y leer codigo. Cuatro clases de fundamento y un "
        "proyecto que se defiende."
    ),
    "requisitos": (
        "Python 3.10 o superior y un editor. Nada mas: ni frameworks, ni API keys, ni cuenta "
        "en la nube. Todos los datos de practica vienen incluidos y son ficticios. Si ya dirigiste "
        "agentes a producir archivos, estas en el punto de partida correcto."
    ),
    "regla": (
        "El entregable es la salida real de la herramienta, no su descripcion. Si no lo corriste, "
        "no esta hecho. Si fallo, lo dices. Un <code>.md</code> que cuenta lo que hiciste no es un "
        "entregable; un script con su prueba pasando, si. Este curso no tiene una sola pregunta "
        "cuya respuesta sea copiar la explicacion de arriba."
    ),
    "proyecto_html": """
<p>Un transformador de cartas del Coordinador en tres etapas, cada una con su prueba:</p>
<ol>
  <li><b>Normalizar.</b> Leer un export semicolon-delimited y un <code>.xlsx</code> de varias hojas,
  y emitir un CSV canonico. Las fuentes no coinciden entre si (fecha en dos formatos, una fila con
  la empresa en blanco) y el transformador debe fallar fuerte o corregir de forma declarada.</li>
  <li><b>Clasificar.</b> Aplicar reglas de mora y criticidad desde un YAML a los registros limpios.</li>
  <li><b>Reportar.</b> Emitir el listado priorizado y el resumen que se manda por correo, con
  cifras que cuadren con la fuente.</li>
</ol>
<p>Cada etapa se entrega con su <code>test_*.py</code>. La etapa 3 no se acepta si el resumen
no cuadra con el detalle: ese es el error tipico de estos encargos y el que mas caro se paga.</p>
""",
    "aprueba_html": """
<p>No hay nota ni certificado. Se aprueba cuando pueden mostrar cuatro cosas, en este orden:</p>
<ol>
  <li>El proyecto del curso corriendo de punta a punta con un comando.</li>
  <li>Una prueba que <b>falla</b> cuando se rompe el codigo a proposito, y se ve el rojo.</li>
  <li>Un informe de una pagina con el error que encontraron y como lo detectaron.</li>
  <li>La explicacion, en cinco minutos y sin abrir el codigo, de por que el diseno que eligieron
  aguanta el proximo archivo distinto.</li>
</ol>
<p>El formato de la ultima prueba sigue al examen Specialist de Palantir: te dan un enunciado,
construyes, y despues te lo modifican sin las herramientas de IA. Si pueden hacer el punto 4,
aprendieron lo que este curso venia a ensenar.</p>
""",
}


MODULOS = [
    # ─────────────────────────── 01 ───────────────────────────
    {
        "n": 1,
        "titulo": "Saber que hacer no basta",
        "kicker": "Clase 01 · el criterio",
        "minutos": 12,
        "resumen": "Por que dirigir a un agente es una habilidad distinta de programar, y donde se rompe cuando no sabes leer el resultado.",
        "cuerpo": [
            ("p", "Hay dos formas de trabajar con un agente. La primera es pedir algo y aceptar la respuesta si suena razonable. La segunda es pedir algo, saber de antemano como se ve que salio bien, y comprobarlo. La diferencia entre las dos no es tecnica: es si puedes detectar cuando el agente se equivoco."),
            ("p", "Un agente no falla fuerte. Falla con silencio: devuelve cero filas donde habia tres, redondea un total, o ignora una columna que no encontraba. Si no existe una comprobacion independiente, ese silencio llega hasta el cliente como si fuera un dato."),
            ("h", "Los cuatro saberes"),
            ("p", "Para usar agentes con responsabilidad se necesitan cuatro cosas, y ninguna es escribir Python elegante:"),
            ("tabla", ["Saber", "Que significa en la practica", "Como se adquiere"],
             [
                 ["Que hacer", "el criterio del negocio: que problema vale la pena, que se descarta", "oficio; ya lo tienes"],
                 ["Que esperar", "la salida exacta que distingue exito de falla", "se escribe ANTES de pedir"],
                 ["Como comprobarlo", "la prueba que falla si el resultado esta mal", "es la materia de este curso"],
                 ["Que leer", "entrar al codigo generado cuando la prueba no alcanza", "practica corta y concreta"],
             ]),
            ("nota", "Casi todo el mundo tiene el primer saber y le falta el segundo.", "Sin el segundo no hay tercero posible: no puedes verificar lo que no definiste.", "ojo"),
            ("h", "Como se ve en concreto"),
            ("p", "Este es un pedido malo y otro bueno. El malo no esta mal escrito: esta incompleto en el punto que importa."),
            ("codigo", "Pedido sin criterio de exito", "texto",
             "«Hazme un script que lea el excel de cartas y me diga cuales estan atrasadas»\n\n"
             "Problemas:\n"
             "  - no dice que hoja del excel\n"
             "  - no dice si 'atrasada' son 30, 45 o 60 dias\n"
             "  - no dice que hacer con filas sin empresa\n"
             "  - no dice como sabremos que conto bien",
             "El agente va a elegir las cuatro cosas por ti y a no avisarte de sus elecciones."),
            ("codigo", "El mismo pedido, especificado", "texto",
             "Lee la hoja 'Cartas' de data/cartas_ejemplo.xlsx.\n"
             "Emite data/atrasadas.csv con estas columnas exactas:\n"
             "  carta;empresa;tipo;mora_dias;nivel\n"
             "Regla: nivel = 'critico' si mora_dias >= 60, 'alerta' si >= 30, 'ok' si < 30.\n"
             "Si una fila trae la empresa en blanco: aborta con exit code 2 y el mensaje\n"
             "  \"fila N sin empresa\" en stderr. No la omitas en silencio.\n"
             "Al terminar imprime: total de filas leidas y total de atrasadas.\n"
             "Entrega tambien tests/test_atrasadas.py con un test por cada regla.",
             "Cambio la especificacion, no el agente. Ahora se puede comprobar."),
            ("p", "Fijate en las tres decisiones que hace el segundo pedido y no el primero: define el contrato (columnas exactas), define el fracaso (exit code y mensaje) y exige la prueba en el mismo encargo."),
            ("nota", "Por que la prueba va en el mismo pedido", "Si la pides despues, ya tienes codigo que quieres que este bien, y eso sesga la prueba. Pedirla con el codigo la vuelve una condicion del trabajo, no un tramite.", "ok"),
            ("ejercicio", "Ejercicio 1 · especificar antes de pedir", "METIDO", """
<p>Tomen un pedido real que le hayan hecho a un agente en los ultimos dias. Reescribanlo con los
cuatro elementos: entrada exacta, salida exacta, comportamiento ante el error, y como se comprueba.</p>
<p>No ejecuten nada todavia. Guardenlo en <code>especificaciones/mi-pedido.md</code> y traiganlo
a la clase 2.</p>
"""),
            ("nota", "Saber que hacer es criterio, no sintaxis.", "El criterio es lo que sobra en un buen product owner y falta en un ingeniero junior. Pero sin la segunda columna de la tabla de arriba, el criterio no se puede transferir a una maquina.", "info"),
            ("verificar", """<p>El ejercicio 1 se verifica asi: alguien distinto lee la reescritura y puede responder tres preguntas sin preguntarte nada. Cual es la entrada exacta. Cual es la salida exacta. Que pasa si falta un dato.</p>
<p>Si alguna respuesta es "depende", el pedido no estaba especificado. Reescribir hasta que las tres tengan una respuesta unica.</p>"""),
        ],
        "quiz": [
            {"pregunta": "Cual es la diferencia practica entre trabajar con un agente y trabajar con un junior?",
             "opciones": [
                 "No hay diferencia: ambos hay que supervisarlos",
                 "El junior pregunta cuando duda; el agente decide en silencio y sigue",
                 "El agente escribe codigo con otra sintaxis",
                 "El junior necesita mas tiempo para la misma tarea"],
             "correcta": 1,
             "explica": "El riesgo del agente no es que se equivoque: es que no dice que eligio. El junior duda en voz alta; el agente completa el hueco con una suposicion razonable y sigue."},
            {"pregunta": "Cual de estos pedidos tiene criterio de exito verificable?",
             "opciones": [
                 "«Procesa el excel y dejalo ordenado»",
                 "«Genera un reporte de las cartas atrasadas»",
                 "«Lee la hoja Cartas y emite atrasadas.csv con columnas carta, tipo, mora_dias y nivel, clasificando por los cortes del YAML»",
                 "«Hazme un script de mora parecido al que hicimos la otra vez»"],
             "correcta": 2,
             "explica": "Solo el segundo nombra la entrada, la salida exacta y el criterio de clasificacion. Los otros dejan el contrato y los cortes a criterio del agente."},
            {"pregunta": "Por que la prueba conviene pedirla en el mismo encargo y no despues?",
             "opciones": [
                 "Porque las pruebas solo sirven el primer dia",
                 "Porque tarda menos",
                 "Porque el agente se olvida de lo que hizo",
                 "Porque si la escribes mirando codigo que quieres que este bien, la acomodas a lo que el codigo hace"],
             "correcta": 3,
             "explica": "El sesgo de confirmacion aplica igual a las personas. Escribir la prueba antes del codigo (o pedirla junto) fuerza a declarar el contrato, no a justificar lo que ya esta escrito."},
            {"pregunta": "Un script devuelve cero filas donde deberia devolver tres. Que fallo primero?",
             "opciones": [
                 "El archivo de entrada estaba corrupto",
                 "El agente escribio codigo incorrecto",
                 "Nadie definio como se veia un resultado correcto, asi que el vacio paso como valido",
                 "Python no maneja bien los archivos Excel"],
             "correcta": 0,
             "explica": "Cero filas no es un error visible: es una salida valida del codigo. Sin una expectativa escrita sobre el contenido, ningun sistema la va a marcar como falla."},
            {"pregunta": "Que significa que un agente falle en silencio?",
             "opciones": [
                 "Que produce una salida valida en forma y vacia o desplazada en contenido",
                 "Que no encuentra la libreria instalada",
                 "Que lanza una excepcion de Python",
                 "Que se queda colgado sin responder"],
             "correcta": 2,
             "explica": "La excepcion y el cuelgue se ven. El fallo caro es el que devuelve un archivo con las columnas correctas y los valores equivocados."},
        ],
    },

    # ─────────────────────────── 02 ───────────────────────────
    {
        "n": 2,
        "titulo": "Un spec que se puede verificar",
        "kicker": "Clase 02 · el contrato",
        "minutos": 16,
        "resumen": "Entrada, salida, errores y criterio de aceptacion, ya como codigo: el tipo como contrato y la verificacion como funcion.",
        "cuerpo": [
            ("p", "Un spec no es una descripcion en prosa. Es un objeto que el codigo puede comprobar. En Python, la forma mas barata de escribirlo es una funcion de validacion y un tipo de datos con nombre."),
            ("h", "El type hint no es decoracion"),
            ("p", "Un type hint dice que forma tiene un dato y sirve para dos cosas: el editor te avisa antes de ejecutar, y el agente escribe mejor cuando el contrato esta en el codigo. Un agente que ve <code>def clasificar(mora_dias: int | None) -> str</code> ya sabe que el vacio es un caso a resolver y no un detalle."),
            ("codigo", "El contrato primero", "python",
             '"""contrato.py — el spec del transformador, en codigo.\n\nNada de este archivo lee datos: solo declara que es valido.\n"""\n'
             'from dataclasses import dataclass\n\n\n'
             '@dataclass(frozen=True)\n'
             'class Carta:\n'
             '    numero: int\n'
             '    empresa: str\n'
             '    rut: str\n'
             '    tipo: str          # uno de: PRS, SSCC, PMU, SCADA\n'
             '    mora_dias: int     # 0 si la fuente no trae el dato\n'
             '    estado: str\n\n\n'
             'class FilaInvalida(ValueError):\n'
             '    """La fuente trae una fila que no se puede normalizar."""\n\n\n'
             'def validar(c: Carta) -> None:\n'
             '    """Levanta FilaInvalida si la carta no cumple el contrato."""\n'
             '    if not c.empresa.strip():\n'
             '        raise FilaInvalida(f"carta {c.numero}: empresa vacia")\n'
             '    if c.tipo not in {"PRS", "SSCC", "PMU", "SCADA"}:\n'
             '        raise FilaInvalida(f"carta {c.numero}: tipo desconocido {c.tipo!r}")\n'
             '    if c.mora_dias < 0:\n'
             '        raise FilaInvalida(f"carta {c.numero}: mora negativa")\n',
             "El contrato son tres cosas: una estructura, los valores permitidos y la excepcion con nombre."),
            ("nota", "Una excepcion propia con nombre, no ValueError generico", "El nombre dice quien falla. Un <code>FilaInvalida</code> se puede capturar y reportar; un <code>Exception</code> cualquiera se pierde entre errores de Python.", "ok"),
            ("h", "La verificacion, como funcion"),
            ("p", "La segunda pieza del spec es la funcion que dice si el resultado esta bien. No es un test todavia: es una funcion del codigo, que el test va a llamar."),
            ("codigo", "verificar.py — el criterio de aceptacion escrito una vez", "python",
             '"""verificar.py — como sabemos que el resultado esta bien."""\n'
             'from contrato import Carta, validar\n\n\n'
             'def verificar_salida(cartas: list[Carta], reglas: dict) -> list[str]:\n'
             '    """Devuelve la lista de problemas. Lista vacia = salida aceptable."""\n'
             '    problemas: list[str] = []\n\n'
             '    # 1. toda carta cumple el contrato\n'
             '    for c in cartas:\n'
             '        try:\n'
             '            validar(c)\n'
             '        except FilaInvalida as e:\n'
             '            problemas.append(f"contrato: {e}")\n\n'
             '    # 2. no hay cartas duplicadas\n'
             '    numeros = [c.numero for c in cartas]\n'
             '    repetidos = {n for n in numeros if numeros.count(n) > 1}\n'
             '    if repetidos:\n'
             '        problemas.append(f"numeros repetidos: {sorted(repetidos)}")\n\n'
             '    # 3. los campos permitidos vienen del YAML, no escritos a mano\n'
             '    for c in cartas:\n'
             '        if c.tipo not in reglas["tipos_validos"]:\n'
             '            problemas.append(f"tipo fuera de reglas: {c.tipo}")\n\n'
             '    return problemas\n',
             "No conoce ninguna regla de negocio propia: todas entran por el diccionario."),
            ("h", "Especificar el fracaso, no solo el exito"),
            ("p", "Un spec sin comportamiento ante el error es medio spec. Tienen que quedar escritas tres cosas: que excepcion, con que mensaje, y con que exit code termina el programa. La ultima es la que mira un cron job o un CI, y la que evita que un fallo pase como exito."),
            ("codigo", "El error tambien es parte del contrato", "python",
             'import sys\n\n'
             'def main() -> int:\n'
             '    try:\n'
             '        cartas = leer_todo("data/cartas_ejemplo.xlsx")\n'
             '    except FilaInvalida as e:\n'
             '        print(f"error: {e}", file=sys.stderr)\n'
             '        return 2                       # 2 = datos malos, distinto de 1 = crash\n'
             '    escribir_csv(cartas, "data/cartas_norm.csv")\n'
             '    print(f"ok: {len(cartas)} cartas")\n'
             '    return 0\n\n\n'
             'if __name__ == "__main__":\n'
             '    raise SystemExit(main())\n',
             "Salir con 2 cuando los datos estan mal y con 1 cuando el codigo revienta permite automatizar sin adivinar."),
            ("ejercicio", "Ejercicio 2 · escribir el contrato del proyecto", "METIDO", """
<p>Escriban <code>contrato.py</code> y <code>verificar.py</code> del proyecto del curso, con la
estructura <code>Carta</code>, la excepcion <code>FilaInvalida</code> y una funcion
<code>verificar_salida</code> con al menos tres reglas.</p>
<p>Regla dura: <code>contrato.py</code> no puede leer archivos. Si tiene un <code>open</code> o un
<code>read_excel</code>, el contrato esta mezclado con la carga y hay que separarlo.</p>
<p><b>Trampa.</b> La fuente del ejercicio trae una fila con la empresa en blanco y otra con el
numero de carta repetido. Si su <code>verificar_salida</code> no reporta las dos, no esta
verificando, esta pasando.</p>
"""),
            ("verificar", """<p>Correr <code>python -c &quot;import contrato&quot;</code> no basta. La prueba de que el contrato
sirve es que <code>verificar_salida</code> devuelva una lista NO vacia con los datos malos incluidos a
proposito, y vacia con los datos buenos. Eso se hace en la clase 4.</p>"""),
            ("nota", "El prompt es el spec, y el spec es el prompt.", "Una vez que tienen <code>contrato.py</code> y <code>verificar.py</code>, el agente trabaja contra un contrato en el codigo. Ya no hay que repetirle reglas en el chat y ya no puede cambiar el criterio sin que salte una prueba.", "info"),
        ],
        "quiz": [
            {"pregunta": "Para que sirve de verdad un type hint cuando diriges un agente?",
             "opciones": [
                 "Para que el contrato quede en el codigo y el agente resuelva el caso vacio en vez de inventarlo",
                 "Para que el editor muestre colores",
                 "Para que Python ejecute mas rapido",
                 "Solo para documentacion, no tiene efecto"],
             "correcta": 2,
             "explica": "Un <code>int | None</code> obliga a decidir que pasa con el None. Sin esa marca, el agente elige por ti y no lo dice."},
            {"pregunta": "Que debe hacer un script cuando una fila de la fuente viene sin empresa?",
             "opciones": [
                 "Abortar con excepcion, mensaje claro y exit code distinto de cero",
                 "Dejar la columna vacia en la salida",
                 "Omitir la fila y seguir, para no romper el proceso",
                 "Rellenar con la empresa de la fila anterior"],
             "correcta": 3,
             "explica": "Omitir en silencio es el error caro: el conteo queda mal y nadie se entera. Un exit code distinto de cero permite que el proceso que lo llama lo detecte."},
            {"pregunta": "Cual es la diferencia entre un test y una funcion de verificacion?",
             "opciones": [
                 "El test es mas rapido",
                 "La funcion de verificacion no puede usar Python",
                 "Ninguna, es el mismo archivo con otro nombre",
                 "La funcion de verificacion defina el criterio y el test lo ejecuta sobre datos concretos"],
             "correcta": 0,
             "explica": "La funcion declara QUE es aceptable, una vez. El test ejecuta esa funcion contra un caso concreto y muestra rojo o verde. Separarlos permite reusar el criterio en el pipeline."},
            {"pregunta": "Por que conviene usar un exit code propio para 'datos malos' y no el mismo que un crash?",
             "opciones": [
                 "Porque Python lo exige",
                 "Para que el mensaje se vea mas corto",
                 "Por convencion de estilo, no tiene efecto practico",
                 "Porque el proceso que llama puede distinguir un problema de datos de un bug de codigo y reaccionar distinto"],
             "correcta": 1,
             "explica": "Un cron o un CI mira el codigo de salida antes que el log. Con exit 2 aislado puede, por ejemplo, pedir la fuente corregida en vez de levantar una alerta de caida."},
            {"pregunta": "Que le falta a este spec: «lee el xlsx y escribe un csv con las cartas atrasadas»?",
             "opciones": [
                 "El nombre del archivo de salida, la definicion de atrasada y el comportamiento ante filas malas",
                 "Solo el nombre del agente que lo va a hacer",
                 "La version de Python",
                 "Nada, esta completo"],
             "correcta": 3,
             "explica": "Entrada, salida y criterio del error son las tres piezas de un spec. Faltando una, el agente decide y el resultado no se puede comprobar."},
        ],
    },

    # ─────────────────────────── 03 ───────────────────────────
    {
        "n": 3,
        "titulo": "Romper a proposito",
        "kicker": "Clase 03 · pruebas y mutaciones",
        "minutos": 18,
        "resumen": "Como se escribe una prueba que falla de verdad, y como se comprueba que la prueba no es decorativa: mutaciones.",
        "cuerpo": [
            ("p", "Una prueba que nunca fallo no es una prueba: es un adorno. Lo que hay que construir no es una prueba que pase, sino una que se ponga roja cuando el codigo esta mal. Esa es la unica propiedad que sirve, y no se consigue leyendo codigo: se consigue rompiendo el codigo a proposito."),
            ("h", "El test minimo"),
            ("codigo", "test_clasificar.py — con pytest", "python",
             'from clasificar import clasificar\n\n\n'
             'def test_critico_en_el_corte_exacto():\n'
             '    assert clasificar(60) == "critico"\n\n\n'
             'def test_alerta_justo_bajo_el_corte():\n'
             '    assert clasificar(59) == "alerta"\n\n\n'
             'def test_cero_es_ok():\n'
             '    assert clasificar(0) == "ok"\n\n\n'
             'def test_mora_desconocida_no_revienta():\n'
             '    assert clasificar(None) == "sin dato"\n',
             "Cuatro tests. Los bordes 59 y 60 son los que separan una regla bien implementada de una aproximada."),
            ("nota", "Los casos de borde antes que el caso feliz", "Un test con 45 dias que da alerta pasa igual con un > en vez de >=. Es el de 60 el que distingue. Escriban siempre el valor del corte y el del corte menos uno.", "ok"),
            ("h", "La prueba no es del codigo: es del contrato"),
            ("p", "Si la prueba esta escrita contra un detalle interno (el nombre de una variable, el orden de un diccionario), cambia el codigo y la prueba se vuelve a escribir, y ahi dejo de servir. Escriban la prueba contra la interfaz: que entra, que sale, que excepcion."),
            ("codigo", "La prueba de la clase que si sirve", "python",
             'import pytest\n'
             'from contrato import Carta, FilaInvalida\n'
             'from normas import normalizar_fila\n\n\n'
             'FILA_SIN_EMPRESA = {"carta": 1171, "empresa": "", "rut": "12.345.678-9",\n'
             '                    "tipo": "PRS", "mora": 5, "estado": "Abierta"}\n\n\n'
             'def test_fila_sin_empresa_aborta_y_no_sigue():\n'
             '    with pytest.raises(FilaInvalida, match="1171.*empresa"):\n'
             '        normalizar_fila(FILA_SIN_EMPRESA)\n\n\n'
             'def test_mora_vacia_es_cero_y_queda_declarado():\n'
             '    fila = dict(FILA_SIN_EMPRESA, empresa="TRANSMEL S.A.", mora=None)\n'
             '    c = normalizar_fila(fila)\n'
             '    assert c.mora_dias == 0\n',
             "La prueba no depende de como esta implementado normalizar_fila, solo de lo que promete."),
            ("h", "Mutar: comprobar que la prueba sirve"),
            ("p", "Consiste en romper el codigo a proposito y ver si la prueba se entera. Si cambias <code>>=</code> por <code>></code> y la prueba sigue verde, la prueba no medía el corte. Es barato de hacer a mano y es la diferencia entre una suite que informa y una que tranquiliza en falso."),
            ("codigo", "mutar.py — romper y deshacer, sin dependencias", "python",
             '"""Aplica una mutacion al codigo, corre los tests, restaura el original."""\n'
             'import shutil, subprocess, sys, tempfile\n'
             'from pathlib import Path\n\n\n'
             'MUTACIONES = [\n'
             '    ("clasificar.py", "mora_dias >= 60", "mora_dias > 60", "corte critico"),\n'
             '    ("clasificar.py", "mora_dias >= 30", "mora_dias > 30", "corte alerta"),\n'
             '    ("clasificar.py", "return \\"sin dato\\"", "return \\"ok\\"", "mora desconocida"),\n'
             '    ("normas.py", "if not fila[\\"empresa\\"].strip():", "if False:", "empresa vacia"),\n'
             ']\n\n\n'
             'def aplicar(archivo: Path, viejo: str, nuevo: str) -> bool:\n'
             '    txt = archivo.read_text(encoding="utf-8")\n'
             '    if viejo not in txt:\n'
             '        print(f"  !! no encontre {viejo!r} en {archivo.name}")\n'
             '        return False\n'
             '    archivo.write_text(txt.replace(viejo, nuevo, 1), encoding="utf-8")\n'
             '    return True\n\n\n'
             'def main() -> int:\n'
             '    sobrevivientes = 0\n'
             '    for archivo, viejo, nuevo, etiqueta in MUTACIONES:\n'
             '        ruta = Path(archivo)\n'
             '        original = ruta.read_text(encoding="utf-8")\n'
             '        try:\n'
             '            if not aplicar(ruta, viejo, nuevo):\n'
             '                sobrevivientes += 1\n'
             '                continue\n'
             '            r = subprocess.run([sys.executable, "-m", "pytest", "-q"],\n'
             '                               capture_output=True, text=True)\n'
             '        finally:\n'
             '            ruta.write_text(original, encoding="utf-8")   # deshacer SIEMPRE\n'
             '        estado = "detectada" if r.returncode != 0 else "SOBREVIVIO"\n'
             '        if r.returncode == 0:\n'
             '            sobrevivientes += 1\n'
             '        print(f"{etiqueta:22s} -> {estado}")\n'
             '    print(f"\\nmutaciones que sobrevivieron: {sobrevivientes}")\n'
             '    return 1 if sobrevivientes else 0\n\n\n'
             'if __name__ == "__main__":\n'
             '    raise SystemExit(main())\n',
             "El finally que restaura el archivo es lo que evita dejar el codigo roto si una mutacion revienta a mitad."),
            ("salida", "corte critico            -> detectada\ncorte alerta             -> detectada\nmora desconocida         -> detectada\nempresa vacia            -> detectada\n\nmutaciones que sobrevivieron: 0"),
            ("nota", "Una mutacion que sobrevive no es un bug del mutador", "Significa exactamente lo que dice: hay una regla del negocio que tu suite no comprueba. Cada sobreviviente es un test que falta.", "ojo"),
            ("ejercicio", "Ejercicio 3 · hacer que cuatro mutaciones mueran", "METIDO", """
<p>Implementen <code>clasificar.py</code> y <code>normas.py</code> del proyecto, con este
contrato: <code>clasificar(mora: int | None) -> str</code> devuelve <code>critico</code>,
<code>alerta</code>, <code>ok</code> o <code>sin dato</code>, con cortes 60 y 30 leidos del
YAML que esta en <code>data/reglas.yaml</code>.</p>
<p>Despues corran <code>python mutar.py</code> y ajusten sus tests hasta que el resultado sea
<code>mutaciones que sobrevivieron: 0</code>.</p>
<p><b>Prohibido</b> cambiar el mutador para que pase. Si una mutacion sobrevive, el problema es
la suite, no el mutador. Y ojo con el pitfall del mutador: si dice <code>no encontre ...</code>,
el ancla de la mutacion esta mal escrita, no estas comprobando nada, y cuenta como sobreviviente.</p>
"""),
            ("verificar", """<p>La prueba de que este paso esta hecho no es el verde: es el rojo. Corran <code>pytest -q</code>
con las cuatro mutaciones aplicadas a mano, una por vez, y capturen el rojo de cada una. Cuatro capturas
de fallo valen mas que un resumen diciendo que los tests pasan.</p>"""),
        ],
        "quiz": [
            {"pregunta": "Que significa que una mutacion 'sobreviva'?",
             "opciones": [
                 "Que la suite de tests no comprueba esa regla del negocio",
                 "Que el codigo mutado sigue cumpliendo el contrato",
                 "Que hay que reescribir todo el proyecto",
                 "Que el mutador tiene un bug"],
             "correcta": 3,
             "explica": "Sobrevivir = el codigo se rompio y los tests siguen verdes. El bug esta en la suite que no mira esa regla, no en el codigo."},
            {"pregunta": "Que par de valores comprueba mejor una regla de corte en 60?",
             "opciones": [
                 "59 y 60",
                 "0 y 200",
                 "30 y 60",
                 "45 y 90"],
             "correcta": 0,
             "explica": "Solo el borde inferior distingue <code>>= 60</code> de <code>> 60</code>. Valores lejanos al corte pasan igual con cualquiera de las dos implementaciones."},
            {"pregunta": "Por que la prueba debe escribirse contra la interfaz y no contra el detalle interno?",
             "opciones": [
                 "Porque los nombres internos cambian menos",
                 "Porque es mas corta",
                 "Porque asi sobrevive a los cambios de implementacion y sigue midiendo el contrato",
                 "Porque pytest no permite otra cosa"],
             "correcta": 1,
             "explica": "Una prueba atada a un detalle de implementacion se rompe cuando el codigo mejora y deja de informar sobre el contrato. Su valor es medir la promesa, no la forma."},
            {"pregunta": "Que debe hacer el mutador si no encuentra la cadena a reemplazar?",
             "opciones": ["Ignorarlo y seguir en verde",
                          "Reportarlo como mutacion no aplicada y contar la como sobreviviente",
                          "Reescribir el archivo completo",
                          "Lanzar una excepcion y salir"],
             "correcta": 2,
             "explica": "Es el fallo mas peligroso del mutador: si la ancla esta mal, no muta nada, los tests pasan y parece que todo esta bien. Hay que reportarlo como sobreviviente."},
            {"pregunta": "Cuanto vale una suite de 40 tests que nunca se vio en rojo?",
             "opciones": [
                 "No se puede saber",
                 "Mucho, mide mucho",
                 "Lo mismo que una de 4 que si se vio fallar",
                 "Poco: no hay evidencia de que pueda detectar un error"],
             "correcta": 0,
             "explica": "Un test que nunca fallo no probó que sepa fallar. La evidencia de que una prueba sirve es haberla visto roja con el codigo roto."},
        ],
    },

    # ─────────────────────────── 04 ───────────────────────────
    {
        "n": 4,
        "titulo": "Leer el codigo cuando la prueba no alcanza",
        "kicker": "Clase 04 · depuracion sin preguntar",
        "minutos": 16,
        "resumen": "print, pdb y errores que mienten. Como encontrar la causa sin volver a pedirle al agente que lo arregle.",
        "cuerpo": [
            ("p", "Hay un momento en que la prueba no basta: no falla, pero el resultado es raro. Ahi aparece la habilidad que no da ningun tutorial, y que es la razon por la que pedirle al agente que lo arregle a ciegas sale mal: el agente arregla lo que describe el mensaje, no lo que esta pasando."),
            ("h", "El caso tipico: el total no cuadra"),
            ("p", "El detalle tiene siete filas, el resumen dice cinco. La prueba de clasificacion pasa. La prueba de normalizacion pasa. Algo entre las dos se come dos filas, y ahi hay que ir al dato, no al codigo."),
            ("codigo", "triaje.py — la escalera de depuracion", "python",
             '"""Tres assertions que se corren al principio del pipeline.\n'
             'Cada una dice QUE se espera, no que se observa.\n'
             '"""\n'
             'from normas import leer_todo\n\n\n'
             'filas_crudas = leer_todo("data/cartas_ejemplo.xlsx")   # antes de normalizar\n'
             'print(f"crudas   : {len(filas_crudas)}")\n\n'
             'validas = []\n'
             'for i, f in enumerate(filas_crudas, start=1):\n'
             '    try:\n'
             '        validas.append(validar_normalizar(f))\n'
             '    except FilaInvalida as e:\n'
             '        print(f"descartada fila {i}: {e}")\n\n'
             'print(f"validas  : {len(validas)}")\n'
             'assert len(validas) >= 1, "todo descartado: revisar el contrato, no los datos"\n'
             'print(f"esperado : {len(filas_crudas) - descartadas_esperadas}")   # del spec\n',
             "Cada linea imprime un numero con su nombre. La diferencia entre 'crudas' y 'validas' es donde vive el bug."),
            ("nota", "El bug casi nunca esta donde duele", "Si el total no cuadra, no empieces por el total. Empieza por la entrada y baja contando. Los numeros en el camino dicen en que linea se pierden las filas.", "ok"),
            ("h", "pdb cuando print no alcanza"),
            ("p", "Cuando el estado tiene estructuras anidadas, imprimir miente o es ilegible. Ahi se usa el depurador: se para el programa en la linea, se mira una variable, se avanza una instruccion."),
            ("codigo", "Lo minimo de pdb que hay que saber", "texto",
             "# poner el punto de parada con el editor, o en el codigo:\nbreakpoint()\n\n"
             "Comandos (se escriben en la consola donde quedo parado):\n"
             "  p cartas[0]      muestra una variable           (print)\n"
             "  pp reglas        muestra un dict legible         (pretty print)\n"
             "  n                siguiente linea                 (next)\n"
             "  s                entrar en la funcion            (step)\n"
             "  c                seguir hasta el proximo break   (continue)\n"
             "  q                salir del depurador             (quit)\n\n"
             "# sin tocar el codigo, desde la terminal:\n"
             "python -m pdb transformador.py listar\n",
             "Con saber p, pp, n, s y c se depura el 95% de lo que aparece."),
            ("h", "Los tres errores que mienten"),
            ("tabla", ["Sintoma", "La causa casi siempre es", "Como se comprueba"],
             [
                 ["KeyError en una columna que 'existe'", "espacios o mayusculas en el encabezado real",
                  "imprimir la lista de columnas, no la que crees que hay"],
                 ["El total cuadra con el detalle, pero el detalle esta mal", "el filtro se aplico dos veces o la conversion de fecha se come filas",
                  "contar eslabones: crudas, validas, clasificadas, escritas"],
                 ["'funciona en mi maquina'", "ruta relativa, version de libreria o encoding distinto",
                  "correr con la misma ruta desde otro directorio y comparar el conteo"],
             ]),
            ("codigo", "El error mas frecuente de un export chileno", "python",
             'import pandas as pd\n\n'
             '# La columna se llama literalmente "  Empresa " o "EMPRESA"\n'
             'df = pd.read_excel("data/cartas_ejemplo.xlsx", sheet_name="Cartas")\n'
             'print(repr(list(df.columns)))     # SIEMPRE mirar, nunca asumir\n\n'
             'df.columns = [c.strip() for c in df.columns]        # espacios\n'
             '# y si dos columnas normalizan al mismo nombre, pandas agrega sufijos .1 y .2\n'
             'print(repr(list(df.columns)))\n',
             "Imprimir repr() muestra los espacios invisibles que rompen la busqueda de columna."),
            ("ejercicio", "Ejercicio 4 · encontrar el error con evidencia", "METIDO", """
<p>El transformador se entrega con un error plantado. Hay que encontrarlo sin preguntar como se arregla:
la salida debe incluir el error, la linea del codigo, y la evidencia (el numero de cada eslabon).</p>
<ol>
  <li>Corran <code>python transformador.py reporte</code> completo y guarden la salida.</li>
  <li>Bajen por la escalera: crudas, validas, clasificadas, escritas. Anoten los cuatro numeros.</li>
  <li>Localicen el eslabon donde se pierden o se duplican filas.</li>
  <li>Usen <code>breakpoint()</code> al menos una vez y documenten que vieron.</li>
  <li>Escriban el test que habria detectado el error ANTES de arreglarlo. Primero el rojo, despues el arreglo.</li>
</ol>
<p><b>Entregable.</b> Un texto de veinte lineas: sintoma, evidencia (los cuatro numeros), causa,
linea, el test que lo habria detectado, y como se arreglo.</p>
"""),
            ("nota", "El orden correcto es test primero, arreglo despues.", "Si arreglan primero, no pueden demostrar que el test detecta ese error: cualquier test que pase despues sirve. Escrito antes, el rojo es la evidencia.", "ojo"),
            ("verificar", """<p>La evidencia del ejercicio 4 no es el arreglo: son los cuatro numeros. Crudas, validas, clasificadas, escritas. Si no puedes mostrar en que eslabon cambia el conteo, no encontraste la causa; corregiste el sintoma.</p>"""),
        ],
        "quiz": [
            {"pregunta": "El resumen dice 5 y el detalle tiene 7 filas. Por donde se empieza?",
             "opciones": ["Por el resumen, es lo que ve el cliente",
                          "Por la entrada: contar crudas y bajando, hasta ver en que eslabon se pierden filas",
                          "Por reescribir el resumen desde cero",
                          "Por preguntarle al agente que cambio"],
             "correcta": 0,
             "explica": "El numero que duele no es el que informa. Contar cada eslabon dice en que linea se pierden las filas, y eso es la causa, no el sintoma."},
            {"pregunta": "Para que sirve pdb frente a print?",
             "opciones": ["Es mas rapido de escribir",
                          "Permite detenerse en una linea y mirar estructuras anidadas sin ensuciar el codigo con prints",
                          "Corrige el error automaticamente",
                          "Reemplaza a las pruebas"],
             "correcta": 1,
             "explica": "pdb es para cuando imprimir es ilegible o hay que avanzar paso a paso. No corrige nada y no reemplaza a las pruebas."},
            {"pregunta": "Un KeyError en una columna que 'si existe'. Que es lo primero que se imprime?",
             "opciones": [
                 "La version de pandas",
                 "El numero de filas",
                 "El contenido de la tabla",
                 "La lista real de columnas con repr(), para ver espacios y mayusculas"],
             "correcta": 2,
             "explica": "En exports reales la columna suele llamarse con espacios o en mayusculas distintas. repr() muestra lo invisible; leer el nombre que uno cree es lo que falla."},
            {"pregunta": "Por que se escribe el test antes de arreglar el error?",
             "opciones": [
                 "Para que no haya que volver a correr nada",
                 "Para que el arreglo sea mas rapido",
                 "Porque pasado el arreglo, cualquier test que pase se considera prueba, y no lo es",
                 "Porque pytest lo exige para registrar el fallo"],
             "correcta": 3,
             "explica": "Escrito despues, el test no demostro que sabia fallar con el error. Escrito antes, el rojo es la evidencia de que detecto justo ese problema."},
            {"pregunta": "Que sigue cuando una prueba no falla pero el resultado es sospechoso?",
             "opciones": [
                 "Reescribir la prueba para que falle",
                 "Pedirle al agente que lo revise",
                 "Aceptar el resultado: el test dice que esta bien",
                 "Localizar el eslabon con conteos y, si no alcanza, usar el depurador"],
             "correcta": 1,
             "explica": "La prueba mide lo que declaraste, no lo que no se te ocurrio. Cuando el resultado es raro y el test pasa, lo que falta es una regla en la prueba, y despues el conteo del pipeline."},
        ],
    },

    # ─────────────────────────── 05 ───────────────────────────
    {
        "n": 5,
        "titulo": "Estilo que el agente escribe bien",
        "kicker": "Clase 05 · la parte corta de Python",
        "minutos": 14,
        "resumen": "Lo que conviene saber para leer y dirigir codigo generado: comprensiones, diccionarios, manejo del vacio y los dos modismos que se usan todos los dias.",
        "cuerpo": [
            ("p", "Esta es la parte corta, y es corta por una razon: no es el curso de Python. Son las cuatro o cinco construcciones que aparecen en practicamente todo el codigo generado, mas los dos modismos sobre el vacio que causan mas rework."),
            ("h", "Comprensiones: leerlas antes que escribir"),
            ("codigo", "Comprension: la forma que usa todo el mundo", "python",
             '# ciclo explicito\n'
             'atrasadas = []\n'
             'for c in cartas:\n'
             '    if c.mora_dias >= 30:\n'
             '        atrasadas.append(c)\n\n'
             '# comprension: misma cosa, y se lee de una vez\n'
             'atrasadas = [c for c in cartas if c.mora_dias >= 30]\n\n'
             '# diccionario: contar por tipo en una linea\n'
             'por_tipo = {}\n'
             'for c in cartas:\n'
             '    por_tipo[c.tipo] = por_tipo.get(c.tipo, 0) + 1\n\n'
             'por_tipo = {}\n'                                 # (reset para el ejemplo)
             'from collections import Counter\n'
             'por_tipo = Counter(c.tipo for c in cartas)\n',
             "Si no cabe en una linea, no es comprension: es un ciclo. Forzar una comprension de tres niveles es peor que el ciclo."),
            ("h", "Diccionarios con get y valor por defecto"),
            ("p", "El 90% de los <code>KeyError</code> en datos reales se evita con <code>.get</code> y decidiendo, en el codigo, que significa el vacio. Y el vacio, en este dominio, tiene tres significados distintos que no se pueden colapsar."),
            ("tabla", ["Valor en la fuente", "Que significa", "Que debe hacer el codigo"],
             [
                 ["la celda no existe", "el export cambio de formato", "fallar fuerte, es un cambio de contrato"],
                 ["la celda existe y esta vacia", "dato no informado", "valor declarado (0 / 'sin dato'), nunca silencio"],
                 ["la celda trae '-' o 'N/A'", "dato que venia negativo o no aplica", "normalizar con una regla explicita"],
             ]),
            ("codigo", "La regla del vacio, escrita una vez", "python",
             'SIN_DATO = {None, "", "-", "N/A", "s/i"}\n\n\n'
             'def a_mora(celda: object) -> int | None:\n'
             '    """Devuelve None solo cuando la fuente dice explicitamente que no hay dato."""\n'
             '    if celda is None:\n'
             '        return None\n'
             '    if isinstance(celda, str):\n'
             '        if celda.strip() in SIN_DATO:\n'
             '            return None\n'
             '        celda = celda.replace(".", "").replace(",", ".")   # formato chileno\n'
             '    try:\n'
             '        return int(float(celda))\n'
             '    except (TypeError, ValueError) as e:\n'
             '        raise FilaInvalida(f"mora no numerica: {celda!r}") from e\n',
             "Nunca convertir el no-informado en cero sin decirlo: cero y desconocido son cosas distintas en el reporte."),
            ("nota", "Un ValueError silenciado es un dato perdido", "El <code>except: pass</code> es el error mas caro que se escribe en estos scripts, y el agente lo escribe si no se le dice que no. Cada excepcion capturada tiene que dejar rastro o re-lanzarse.", "ojo"),
            ("h", "Los dos modismos de todos los dias"),
            ("codigo", "Fechas y rutas", "python",
             'from datetime import date, datetime\n'
             'from pathlib import Path\n\n'
             '# un formato distinto en cada fuente: se declara, no se adivina\n'
             'FORMATOS = ("%d-%m-%Y", "%Y-%m-%d", "%d/%m/%Y")\n\n\n'
             'def a_fecha(texto: str) -> date:\n'
             '    for f in FORMATOS:\n'
             '        try:\n'
             '            return datetime.strptime(texto.strip(), f).date()\n'
             '        except ValueError:\n'
             '            continue\n'
             '    raise FilaInvalida(f"fecha no reconocida: {texto!r}")\n\n\n'
             '# rutas relativas al archivo, nunca relativas al directorio donde estas parado\n'
             'RAIZ = Path(__file__).resolve().parent\n'
             'DATOS = RAIZ / "data"\n'
             'salida = DATOS / "cartas_norm.csv"\n',
             "%d-%m-%Y y %Y-%m-%d no son intercambiables: el 04-03-2026 es marzo para una y abril para la otra."),
            ("nota", "El 04-03-2026", "En Chile una carta del 4 de marzo se escribe 04-03-2026. Leida como <code>%m-%d-%Y</code> se vuelve 3 de abril. Un dia de diferencia en una mora de 60 cambia la clasificacion, y no revienta nada.", "ojo"),
            ("ejercicio", "Ejercicio 5 · normalizar la mora y la fecha, con pruebas", "METIDO", """
<p>Escriban <code>a_mora</code> y <code>a_fecha</code> como arriba, y agreguen a su suite al menos
seis tests:</p>
<ul>
  <li><code>a_mora(None)</code> devuelve <code>None</code>, no cero.</li>
  <li><code>a_mora("")</code> devuelve <code>None</code>.</li>
  <li><code>a_mora("45")</code> devuelve 45.</li>
  <li><code>a_mora("cuarenta")</code> levanta <code>FilaInvalida</code>.</li>
  <li><code>a_fecha("04-03-2026")</code> devuelve el 4 de marzo de 2026 (<b>no</b> el 3 de abril).</li>
  <li><code>a_fecha("2026-03-04")</code> devuelve el 4 de marzo de 2026.</li>
</ul>
<p>Sellen el caso de la fecha con un <code>assert</code> sobre el dia y el mes por separado: los dos
formatos dan una fecha valida, asi que solo comprobando el dia se distingue cual se aplico.</p>
"""),
            ("verificar", """<p>Con la prueba del 4 de marzo escrita, cambien <code>FORMATOS</code> y dejen
<code>%m-%d-%Y</code> primero. La prueba debe ponerse roja. Si no se pone roja, el test compara objetos
fecha sin mirar dia y mes, y no mide lo que cree medir.</p>"""),
        ],
        "quiz": [
            {"pregunta": "Que devuelve a_mora(\"\") si el campo viene vacio en la fuente?",
             "opciones": [
                 "None o 0 segun la version de Python",
                 "0, porque vacio es cero",
                 "-1, para marcarlo",
                 "None, y esa distincion tiene que verse en el reporte"],
             "correcta": 1,
             "explica": "Vacio significa 'no informado', y cero significa 'cero dias de mora'. Colapsarlos es el error que hace que un reporte cierre con cifras que no cuadran."},
            {"pregunta": "Una carta del 4 de marzo escrita 04-03-2026, leida con %m-%d-%Y. Que fecha queda?",
             "opciones": [
                 "Levanta ValueError",
                 "4 de marzo, igual",
                 "3 de abril",
                 "4 de abril"],
             "correcta": 2,
             "explica": "El 04 se interpreta como mes (abril) y el 03 como dia. Da 3 de abril: una fecha valida, un mes de diferencia y ningun error."},
            {"pregunta": "Cuando conviene usar una comprension y cuando un ciclo?",
             "opciones": [
                 "Solo en Python 3.11 o superior",
                 "Siempre comprension, es mas corta",
                 "Cuando cabe en una linea y se lee de una vez; si hay tres niveles, es un ciclo",
                 "Nunca, es mas lenta"],
             "correcta": 3,
             "explica": "La comprension reduce codigo de lectura unica. Metida a la fuerza en lógica de tres niveles es ilegible y el agente la escribe asi cuando se le pide 'en una linea'."},
            {"pregunta": "Que tiene de malo un except: pass en un transformador de datos?",
             "opciones": [
                 "Que hay que importar una libreria",
                 "Es mas lento",
                 "Que convierte un dato perdido en un exito silencioso: la fila desaparece y nadie se entera",
                 "Nada, es una practica aceptada"],
             "correcta": 0,
             "explica": "Cada excepcion capturada tiene que dejar rastro o re-lanzarse. El <code>except: pass</code> es la causa mas comun de 'el total no cuadra'."},
            {"pregunta": "Por que las rutas se arman desde __file__ y no desde el directorio actual?",
             "opciones": [
                 "Porque Windows no permite rutas relativas",
                 "Porque las rutas absolutas son mas rapidas",
                 "Porque es mas corto",
                 "Porque el script debe funcionar igual desde el editor, el terminal o un cron, sin depender de donde se lo lanzo"],
             "correcta": 2,
             "explica": "Es la causa tipica de 'funciona en mi maquina'. La ruta relativa al archivo hace que el resultado no dependa del directorio desde el que se ejecuta."},
        ],
    },

    # ─────────────────────────── 06 ───────────────────────────
    {
        "n": 6,
        "titulo": "Evaluar un resultado de agente",
        "kicker": "Clase 06 · las cuatro capas",
        "minutos": 15,
        "resumen": "Deterministico primero, LLM solo cuando hace falta. Escalares, patrones, reglas de negocio y juicio, con el orden que no se cambia.",
        "cuerpo": [
            ("p", "Cuando el resultado lo produce un agente, la pregunta 'esta bien?' tiene cuatro niveles, y se prueban en orden estricto. El orden importa porque cada capa cuesta mas que la anterior y una respuesta de la capa 4 nunca tapa un error de la capa 1."),
            ("tabla", ["Capa", "Que comprueba", "Costo", "Ejemplo en el proyecto"],
             [
                 ["1 deterministica", "escalares por codigo", "gratis", "total de filas, suma de montos, columnas exactas"],
                 ["2 deterministica", "patrones y formato", "gratis", "todas las cartas empiezan con 'S/E', RUT con guion"],
                 ["3 deterministica", "reglas del negocio", "gratis", "critico = mora >= 60, leido del YAML"],
                 ["4 juicio", "calidad de texto libre", "cuesta: modelo o persona", "¿el resumen comunica la urgencia sin alarmismo?"],
             ]),
            ("nota", "Las tres primeras capas se resuelven sin LLM", "Si puedes expresar la regla como condicion, es codigo. Usar un modelo para comprobar una suma es caro, lento y no determinista. El LLM solo entra cuando el criterio es de redaccion o de matiz.", "ok"),
            ("codigo", "evaluar.py — las tres capas deterministas en una pasada", "python",
             '"""Evalua el resultado del transformador. Solo capas 1 a 3: capa 4 es juicio."""\n'
             'import re\n'
             'from pathlib import Path\n\n'
             'import pandas as pd\n\n'
             'COLUMNAS = ["carta", "empresa", "tipo", "mora_dias", "nivel"]\n'
             'PATRON_INSTALACION = re.compile(r"^S/E [A-Z0-9 ]+ \\d+(\\.\\d+)?KV$")\n'
             'PATRON_RUT = re.compile(r"^\\d{1,2}\\.\\d{3}\\.\\d{3}-[\\dK]$")\n\n\n'
             'def evaluar(csv: Path, reglas: dict) -> list[str]:\n'
             '    errores: list[str] = []\n'
             '    df = pd.read_csv(csv, sep=";")\n\n'
             '    # capa 1: forma y escalares\n'
             '    if list(df.columns) != COLUMNAS:\n'
             '        errores.append(f"columnas: {list(df.columns)} != {COLUMNAS}")\n'
             '    if df["carta"].duplicated().any():\n'
             '        errores.append("cartas duplicadas")\n'
             '    if (df["mora_dias"] < 0).any():\n'
             '        errores.append("mora negativa")\n\n'
             '    # capa 2: patrones\n'
             '    for v in df.loc[df["rut"].notna(), "rut"]:\n'
             '        if not PATRON_RUT.match(str(v)):\n'
             '            errores.append(f"rut con formato raro: {v!r}")\n\n'
             '    # capa 3: reglas del negocio, desde el YAML\n'
             '    mal = df[(df["mora_dias"] >= reglas["corte_critico_dias"]) & (df["nivel"] != "critico")]\n'
             '    if len(mal):\n'
             '        errores.append(f"{len(mal)} cartas criticas mal clasificadas")\n\n'
             '    return errores\n',
             "Cada error es una linea de texto con nombre y numero: se puede leer en un log y contar en un CI."),
            ("h", "Gate: la salida de la evaluacion detiene el proceso"),
            ("codigo", "El eval como compuerta, no como informe", "python",
             'errores = evaluar(Path("data/reporte.csv"), reglas)\n'
             'if errores:\n'
             '    for e in errores:\n'
             '        print(f"FALLA: {e}")\n'
             '    raise SystemExit(3)      # 3 = el resultado no cumple el contrato\n'
             'print("OK: el resultado cumple las tres capas")\n',
             "Un eval que solo imprime se ignora. Uno que devuelve exit code distinto de cero se nota."),
            ("h", "La capa 4, y porque no se automatiza primero"),
            ("p", "El resumen en prosa que se manda por correo no se puede comprobar con una condicion: 'comunica la urgencia' es juicio. Ahi se usa un modelo como juez con una rúbrica escrita, o una persona, y se acepta que hay variabilidad. Lo que no se hace es usar el juez para lo que se puede medir con codigo."),
            ("codigo", "Rubrica para el juez (capa 4), y su limite", "texto",
             "Rubrica, tres criterios binarios:\n"
             "  1. Las cifras del resumen coinciden con las del detalle adjunto.\n"
             "  2. Nombra las tres empresas con mas cartas abiertas, sin inventar ninguna.\n"
             "  3. No afirma causas que no estan en los datos.\n\n"
             "Lo que NO se le pide al juez:\n"
             "  - sumar. Eso es capa 1, y lo hace codigo.\n"
             "  - contar filas. Capa 1 tambien.\n"
             "El juez mira forma y tono; las cifras las comprueba el script verificador.",
             "El error caro de esta capa es dejarle al modelo la aritmetica, que es exactamente lo que peor hace."),
            ("nota", "Que significa 'eval' en el mundo FDE", "Los postings le piden 'evaluate AI outputs with engineering rigor' a un FDE. No es tener un modelo juez: es tener conjuntos de casos, un criterio escrito y una compuerta que se niega a dejar pasar el resultado que no cumple.", "info"),
            ("ejercicio", "Ejercicio 6 · las tres capas como compuerta", "METIDO", """
<p>Escriban <code>evaluar.py</code> con las capas 1, 2 y 3 del proyecto, y hagan que
<code>python transformador.py reporte</code> termine con exit code 3 cuando la evaluacion
encuentre al menos un error.</p>
<p>Despues, planten tres errores a proposito en el CSV de salida (una carta duplicada, un RUT sin
guion, una critica marcada como alerta) y comprueben que la compuerta aborta con exit 3 y los tres
mensajes. Cada error plantado es un caso de eval.</p>
<p><b>Sin numeros escritos a mano:</b> el corte de 60 viene de <code>data/reglas.yaml</code>. Si
aparece un 60 literal en el archivo de evaluacion, movieron el origen del dato.</p>
"""),
            ("verificar", """<p><code>echo $?</code> despues de correr el transformador con los errores plantados
debe dar 3. Con el CSV limpio, 0. Ese par de exit codes es la evidencia de que la compuerta existe.</p>"""),
        ],
        "quiz": [
            {"pregunta": "Cual es el orden correcto al evaluar un resultado de agente?",
             "opciones": [
                 "Solo juicio humano",
                 "Solo escalares",
                 "Juez LLM primero, despues reglas",
                 "Deterministico (escalares, patrones, reglas) y juicio LLM solo para lo que no se puede expresar como condicion"],
             "correcta": 2,
             "explica": "Lo determinístico es gratis, explicable y repetible. El juicio entra donde el criterio es de redaccion o matiz, y nunca para reemplazar una regla que cabe en un if."},
            {"pregunta": "Un eval imprime '3 errores encontrados' pero el proceso termina con exit 0. Que pasa?",
             "opciones": [
                 "El exit code se arregla solo en Linux",
                 "Los errores son menores",
                 "Nada, el informe queda registrado",
                 "El eval no es una compuerta: el proceso que lo llama lo va a dar por exitoso"],
             "correcta": 3,
             "explica": "Un eval que solo imprime es un informe que se ignora. Sin exit code distinto de cero, un cron o un CI no se entera de nada."},
            {"pregunta": "Para que se usa un LLM como juez y para que NO?",
             "opciones": [
                 "Solo para traducir",
                 "Solo para generar datos de prueba",
                 "Para todo: es mas flexible",
                 "Para forma, tono y matiz; nunca para aritmetica ni conteo, que hace peor que el codigo"],
             "correcta": 0,
             "explica": "El modelo es competente juzgando redaccion con una rubrica y malo sumando. La aritmetica y los conteos van a la capa deterministica."},
            {"pregunta": "Que es una compuerta de evaluacion en un pipeline?",
             "opciones": [
                 "Una pantalla de revision manual",
                 "Un modelo que corrige el resultado",
                 "Un informe que se manda por correo",
                 "Una condicion que detiene el proceso cuando el resultado no cumple el criterio"],
             "correcta": 1,
             "explica": "La compuerta obliga a que el resultado pase el criterio antes de salir. Si falla, el proceso no sigue. Es lo que hace que el eval cambie el comportamiento del sistema."},
            {"pregunta": "El corte de criticidad esta en el YAML y ademas escrito como 60 en evaluar.py. Que riesgo crea?",
             "opciones": [
                 "Dos origenes para la misma cifra: cuando cambie uno, el otro queda silenciosamente desactualizado",
                 "Solo un problema de estilo",
                 "Hace el script mas lento",
                 "Ninguno, si son iguales"],
             "correcta": 3,
             "explica": "Una cifra, un solo origen. Con dos copias, el sistema sigue funcionando con el valor viejo y nadie se entera hasta que la clasificacion esta mal en produccion."},
        ],
    },

    # ─────────────────────────── 07 ───────────────────────────
    {
        "n": 7,
        "titulo": "El proyecto: transformador de cartas",
        "kicker": "Clase 07 · entregable",
        "minutos": 45,
        "resumen": "Tres etapas con su prueba cada una, sobre datos reales en formato: CSV semicolon, XLSX multipagina y un YAML de reglas.",
        "cuerpo": [
            ("p", "El proyecto junta las seis clases. Recibe dos fuentes que no coinciden (un export semicolon-delimited con decimales chilenos y un <code>.xlsx</code> con dos hojas y una fila incompleta), normaliza, clasifica con reglas externas, y emite un reporte con su compuerta de evaluacion."),
            ("nota", "Los datos del proyecto son ficticios", "Las empresas, RUT, correos y cartas se inventaron para el ejercicio. Cualquier parecido con un coordinado real es coincidencia. Los formatos, en cambio, imitan los reales: semicolon, decimal con coma, XLSX multipagina y fecha en dos formatos.", "ojo"),
            ("h", "Estructura esperada"),
            ("codigo", "El arbol del entregable", "texto",
             "transformador/\n"
             "├── contrato.py         estructura Carta, excepcion FilaInvalida\n"
             "├── normas.py           a_mora, a_fecha, normalizar_fila, leer_todo\n"
             "├── clasificar.py       clasificar(mora) -> nivel, cortes del YAML\n"
             "├── evaluar.py          capas 1 a 3\n"
             "├── transformador.py    CLI: normalizar | reporte | listar\n"
             "├── mutar.py            cuatro mutaciones\n"
             "├── data/\n"
             "│   ├── cartas_ejemplo.csv     export semicolon, decimal con coma\n"
             "│   ├── cartas_ejemplo.xlsx    hojas Cartas y Contactos\n"
             "│   └── reglas.yaml            cortes y valores permitidos\n"
             "└── tests/\n"
             "    ├── test_normas.py\n"
             "    ├── test_clasificar.py\n"
             "    └── test_evaluar.py\n",
             "Un modulo por responsabilidad. Si contrato.py importa pandas, esta mezclado."),
            ("h", "Las dos fuentes, lado a lado"),
            ("codigo", "data/cartas_ejemplo.csv — formato de export chileno", "texto",
             "N° carta;Fecha carta;Empresa;RUT;Instalacion;Tipo;Mora dias;Estado\n"
             "1124;04-03-2026;CODELCO DIVISION ANDINA;61.704.000-K;S/E LOS ANDES 220KV;PRS;12;Cerrada\n"
             "1131;11-03-2026;MINERA ESCONDIDA LTDA;79.889.320-0;S/E SALAR 110KV;SSCC;48;Abierta\n"
             "1146;19-03-2026;ENGIE ENERGIA CHILE S.A.;76.043.815-6;S/E CARDONES 220KV;PRS;;Abierta\n"
             "1150;02-04-2026;TRANSMEL S.A.;96.594.390-6;S/E EL MIRADOR 66KV;SCADA;75;Abierta\n"
             "1160;02-05-2026;AES ANDES S.A.;94.363.000-9;S/E ALTO JAHUEL 220KV;PMU;90;Abierta\n",
             "Semicolon como separador, fecha dd-mm-aaaa, y mora vacia en la 1146."),
            ("codigo", "data/cartas_ejemplo.xlsx — hoja Cartas, con una fila mala", "texto",
             "N° carta | Fecha carta | Empresa                | RUT           | Tipo  | Mora dias | Estado\n"
             "1124     | 04-03-2026  | CODELCO DIVISION ANDINA| 61.704.000-K  | PRS   | 12        | Cerrada\n"
             "1131     | 11-03-2026  | MINERA ESCONDIDA LTDA  | 79.889.320-0  | SSCC  | 48        | Abierta\n"
             "1145     | 19-03-2026  | ENGIE ENERGIA CHILE    | 76.043.815-6  | PMU   | 3         | Cerrada\n"
             "1152     | 15-04-2026  | CODELCO DIVISION ANDINA| 61.704.000-K  | SSCC  | (vacio)   | Abierta\n"
             "1171     | 20-05-2026  | (SIN EMPRESA)          | 12.345.678-9  | PRS   | 5         | Abierta\n\n"
             "Hoja Contactos: Empresa | Contacto | Cargo | Email\n",
             "La fila 1171 esta a proposito sin empresa: el transformador debe abortar con FilaInvalida y exit 2."),
            ("h", "Etapa 1 — normalizar"),
            ("codigo", "transformador.py — CLI de tres comandos", "python",
             'import sys\n'
             'from pathlib import Path\n\n'
             'from evaluar import evaluar\n'
             'from normas import leer_todo, escribir_csv\n\n'
             'RAIZ = Path(__file__).resolve().parent\n'
             'FUENTES = [RAIZ / "data" / "cartas_ejemplo.csv", RAIZ / "data" / "cartas_ejemplo.xlsx"]\n'
             'SALIDA = RAIZ / "data" / "reporte.csv"\n\n\n'
             'def cmd_normalizar() -> int:\n'
             '    total = 0\n'
             '    for fuente in FUENTES:\n'
             '        cartas = leer_todo(fuente)          # levanta FilaInvalida con numero de carta\n'
             '        print(f"{fuente.name}: {len(cartas)} cartas")\n'
             '        total += len(cartas)\n'
             '    print(f"total: {total}")\n'
             '    return 0\n\n\n'
             'def cmd_reporte() -> int:\n'
             '    cartas = [c for f in FUENTES for c in leer_todo(f)]\n'
             '    reglas = reglas_yaml()\n'
             '    errores = evaluar_datos(cartas, reglas)\n'
             '    if errores:\n'
             '        for e in errores:\n'
             '            print(f"FALLA: {e}")\n'
             '        return 3\n'
             '    escribir_csv(cartas, SALIDA)\n'
             '    print(f"ok: {len(cartas)} cartas -> {SALIDA}")\n'
             '    return 0\n\n\n'
             'COMANDOS = {"normalizar": cmd_normalizar, "reporte": cmd_reporte}\n\n\n'
             'def main(argv: list[str]) -> int:\n'
             '    if len(argv) != 2 or argv[1] not in COMANDOS:\n'
             '        print(f"uso: python transformador.py normalizar|reporte", file=sys.stderr)\n'
             '        return 64\n'
             '    try:\n'
             '        return COMANDOS[argv[1]]()\n'
             '    except FilaInvalida as e:\n'
             '        print(f"datos invalidos: {e}", file=sys.stderr)\n'
             '        return 2\n\n\n'
             'if __name__ == "__main__":\n'
             '    raise SystemExit(main(sys.argv))\n',
             "Una sola forma de capturar el error de datos: en main(), y devolviendo 2."),
            ("salida", "$ python transformador.py normalizar\ndatos invalidos: carta 1171: empresa vacia\n$ echo $?\n2"),
            ("h", "Etapa 2 — clasificar"),
            ("p", "La clasificacion no decide nada por su cuenta: los cortes salen del YAML. Es la diferencia entre un script que se usa un mes y uno que sobrevive el cambio de criterio del cliente."),
            ("codigo", "clasificar.py", "python",
             'from functools import lru_cache\n'
             'from pathlib import Path\n\n'
             'import yaml\n\n'
             'REGLAS = Path(__file__).resolve().parent / "data" / "reglas.yaml"\n\n\n'
             '@lru_cache(maxsize=1)\n'
             'def reglas() -> dict:\n'
             '    return yaml.safe_load(REGLAS.read_text(encoding="utf-8"))\n\n\n'
             'def clasificar(mora_dias: int | None) -> str:\n'
             '    """Nivel de mora segun los cortes del YAML.\n\n'
             '    None significa NO INFORMADO: no es lo mismo que cero dias de mora.\n'
             '    """\n'
             '    if mora_dias is None:\n'
             '        return "sin dato"\n'
             '    r = reglas()\n'
             '    if mora_dias >= r["corte_critico_dias"]:\n'
             '        return "critico"\n'
             '    if mora_dias >= r["corte_alerta_dias"]:\n'
             '        return "alerta"\n'
             '    return "ok"\n',
             "Si cambian el corte en el YAML, no hace falta tocar codigo. Y 'sin dato' es un nivel, no un hueco."),
            ("h", "Etapa 3 — reportar, con compuerta"),
            ("p", "El reporte se emite solo si pasa las tres capas de la clase 6. Ademas: el resumen que se manda por correo tiene que cuadrar con el detalle. Ese cuadre es un test, no una revision a ojo."),
            ("codigo", "tests/test_evaluar.py — el test del cuadre", "python",
             'import csv\n'
             'from pathlib import Path\n\n'
             'from clasificar import clasificar\n\n'
             'RAIZ = Path(__file__).resolve().parent.parent\n\n\n'
             'def leer_detalle() -> list[dict]:\n'
             '    with open(RAIZ / "data" / "reporte.csv", encoding="utf-8", newline="") as f:\n'
             '        return list(csv.DictReader(f, delimiter=";"))\n\n\n'
             'def test_el_resumen_cuadra_con_el_detalle():\n'
             '    filas = leer_detalle()\n'
             '    criticas_en_detalle = sum(1 for f in filas if f["nivel"] == "critico")\n'
             '    resumen = (RAIZ / "data" / "resumen.txt").read_text(encoding="utf-8")\n'
             '    assert f"criticas: {criticas_en_detalle}" in resumen\n\n\n'
             'def test_ninguna_fila_queda_sin_nivel():\n'
             '    assert all(f["nivel"] for f in leer_detalle())\n',
             "El primer test compara el resumen contra el detalle. Es el test que habria evitado casi todos los reportes que no cuadran."),
            ("ejercicio", "Ejercicio 7 · entregar el proyecto funcionando", "METIDO", """
<p>Entreguen el arbol completo de arriba, con:</p>
<ol>
  <li><code>python transformador.py normalizar</code> que aborta con exit 2 y el mensaje
  <code>carta 1171: empresa vacia</code> sobre el XLSX.</li>
  <li><code>python transformador.py reporte</code> que emite <code>data/reporte.csv</code> y
  <code>data/resumen.txt</code>, con exit 0 cuando todo cuadra.</li>
  <li><code>pytest -q</code> en verde, con al menos un test por etapa.</li>
  <li><code>python mutar.py</code> con <code>mutaciones que sobrevivieron: 0</code>.</li>
  <li>Un <code>INFORME.md</code> de veinte lineas: los cuatro numeros del pipeline (crudas,
  validas, clasificadas, escritas) y como los obtuvieron.</li>
</ol>
<p><b>Criterio de aceptacion.</b> Si el CSV y el XLSX se contradicen (el numero 1146 existe en uno con
mora 19-03 y en el otro no), el entregable tiene que decir que contradiccion encontro y cual es la
fuente que mando. Elegir sin decirlo es un rechazo.</p>
"""),
            ("verificar", """<p>Los cinco puntos se comprueban corriendo. Un <code>INFORME.md</code> sin los cuatro
numeros, o con numeros que no coinciden con la salida de <code>normalizar</code>, se rechaza: es la
regla de la casa.</p>"""),
        ],
        "quiz": [
            {"pregunta": "El XLSX trae una fila sin empresa. Cual es el comportamiento correcto?",
             "opciones": [
                 "Abortar con FilaInvalida, numero de carta en el mensaje y exit 2",
                 "Rellenar con 'SIN EMPRESA' y seguir",
                 "Guardarla en un archivo aparte sin avisar",
                 "Omitirla y seguir con el total mas bajo"],
             "correcta": 3,
             "explica": "Omitir o rellenar en silencio cambia el total sin avisar. Abortar con el numero de carta permite que alguien corrija la fuente y vuelva a correr."},
            {"pregunta": "De donde salen los cortes de 60 y 30 dias?",
             "opciones": [
                 "De data/reglas.yaml, un unico origen que el codigo lee",
                 "Del encabezado del Excel",
                 "De la memoria del agente",
                 "De constantes en clasificar.py"],
             "correcta": 0,
             "explica": "Una cifra, un solo origen. Si el cliente cambia el criterio, se edita el YAML y no el codigo; y no hay dos copias que se desincronicen."},
            {"pregunta": "Que debe hacer el test del cuadre del resumen?",
             "opciones": [
                 "Nada, el cuadre se revisa a ojo",
                 "Comprobar que resumen.txt no esta vacio",
                 "Contar las criticas en el detalle y exigir que esa cifra aparezca en el resumen",
                 "Comprobar que el resumen tiene menos de 500 palabras"],
             "correcta": 1,
             "explica": "El desfase entre resumen y detalle es el error tipico de estos encargos. Comparar el conteo del detalle contra el texto del resumen lo detecta sin revision manual."},
            {"pregunta": "Que debe hacer el transformador cuando el CSV y el XLSX se contradicen en el numero de carta?",
             "opciones": ["Usar el ultimo leido",
                          "Promediar",
                          "Reportar la contradiccion y declarar cual es la fuente que manda, antes de seguir",
                          "Ignorar la fila del XLSX"],
             "correcta": 2,
             "explica": "Una contradiccion entre fuentes no se resuelve eligiendo en silencio: se declara la regla de precedencia. Sin eso, el numero cambia segun el orden de lectura, y el resultado no es reproducible."},
            {"pregunta": "Si contrato.py importa pandas, que esta mal?",
             "opciones": [
                 "Que pandas no soporta ese uso",
                 "Nada",
                 "El contrato quedo mezclado con la carga: valida y lee a la vez, y no se puede probar sin archivos",
                 "Solo la velocidad"],
             "correcta": 0,
             "explica": "El contrato declara que es valido, sin entrada/salida. Si importa pandas, valida y carga en el mismo lugar, y las pruebas dependen de archivos reales."},
        ],
    },

    # ─────────────────────────── 08 ───────────────────────────
    {
        "n": 8,
        "titulo": "El examen de salida",
        "kicker": "Clase 08 · evaluacion final",
        "minutos": 30,
        "resumen": "Tres fases como el Specialist de Palantir: planear sin IA, construir con IA y modificar sin IA.",
        "cuerpo": [
            ("p", "Este examen copia el formato del examen Specialist de Palantir, que a su vez es la mejor idea que ha publicado sobre como certificar a alguien que va a tocar datos de un cliente: tres fases con tiempo, y el uso de las herramientas de IA encendido y apagado en fases distintas. No se aprueba con la IA: se aprueba por haber escrito la prueba que la hace innecesaria para comprobar."),
            ("tabla", ["Fase", "Tiempo", "IA permitida", "Que se entrega"],
             [
                 ["1 plan", "20 min", "apagada", "el spec: estructura, salida, errores, casos de borde y como se comprueba"],
                 ["2 construir", "120 min", "encendida", "el codigo y los tests de la fase 1, corriendo"],
                 ["3 modificar", "40 min", "apagada", "un cambio de requerimiento aplicado, con tests actualizados"],
             ]),
            ("h", "El enunciado"),
            ("codigo", "Fase 1 — plan, sin IA", "texto",
             "El cliente entrega dos fuentes de cartas y pide un reporte semanal.\n"
             "Las fuentes NO traen la misma informacion: una trae mora en dias, la otra\n"
             "la trae en horas.\n\n"
             "Entrega, antes de escribir codigo:\n"
             "  1. el contrato del registro normalizado (campos y tipos)\n"
             "  2. la conversion entre horas y dias, y que pasa con los no informados\n"
             "  3. la forma del reporte (columnas, orden, cifras de cierre)\n"
             "  4. cinco casos de borde con el resultado esperado de cada uno\n"
             "  5. como se comprueba que el reporte cuadra con el detalle\n\n"
             "Sin ayuda de IA: se evalúa el criterio, no el tecleo.",
             "Los cinco puntos son el contenido de las clases 1 a 3 aplicado a un caso nuevo."),
            ("codigo", "Fase 2 — construir, con IA", "python",
             '# 120 minutos. Todo lo que quieras de IA, pero al final:\n'
             '#   - python transformador.py reporte   -> exit 0\n'
             '#   - python transformador.py reporte con un dato malo -> exit 2 y mensaje\n'
             '#   - pytest -q                          -> verde\n'
             '#   - python mutar.py                    -> 0 sobrevivientes\n'
             '# Una compuerta de eval que detenga la salida (exit 3) cuando no cuadra.\n',
             "Se puede dirigir al agente todo lo que quieras. Lo que no se puede es no poder comprobar el resultado."),
            ("codigo", "Fase 3 — modificar, sin IA", "texto",
             "El cliente cambia el requerimiento:\n\n"
             "  «Ademas de la mora en dias, el reporte debe traer la severidad por tipo de\n"
             "   instalacion: SSCC y PMU son criticos en cualquier nivel de mora; PRS y SCADA\n"
             "   no. Y las cartas segun su estado: una cerrada deja de contar como atrasada.»\n\n"
             "40 minutos, sin IA:\n"
             "  1. aplicar el cambio\n"
             "  2. actualizar o agregar los tests\n"
             "  3. correr el mutador con al menos dos mutaciones nuevas\n"
             "  4. dejar constancia de que ninguna cifra anterior del resumen quedo huerfana",
             "La fase 3 mide lo que el curso venia a ensenar: que puedas cambiar el codigo sin perdida."),
            ("nota", "Por que la fase 3 es sin IA", "Es la unica forma de saber si la fase 2 dejo un sistema del que sos dueño o un sistema del agente que no sabes tocar. Si en la fase 3 no puedes avanzar, usaste al agente para producir algo sin poder mantenerlo.", "ojo"),
            ("h", "Como se aprueba"),
            ("tabla", ["Criterio", "Peso", "Rechazo directo"],
             [
                 ["Spec completo y comprobable", "20%", "un caso de borde sin resultado esperado"],
                 ["Reporte corre y cuadra con el detalle", "25%", "resumen y detalle con cifras distintas"],
                 ["Tests que fallan cuando deben", "25%", "mutacion sobreviviente"],
                 ["Fase 3 sin IA, con tests actualizados", "20%", "codigo cambiado y prueba sin actualizar"],
                 ["Informe de una pagina", "10%", "cifras sin el origen"],
             ]),
            ("p", "Se aprueba con 70%, pero cualquier 'rechazo directo' anula la nota: no hay compensacion entre haber entregado y haber entregado bien. Es la misma logica de la regla de la casa: la salida real, no su descripcion."),
            ("ejercicio", "Examen", "METIDO", """
<p>Se toma en una sola sesion de tres horas, en este orden y con las reglas de cada fase. No hay
nota numerica que sirva si falta un entregable.</p>
<p><b>Entregable unico.</b> Una carpeta con el codigo funcionando, los tests, la salida de
<code>mutar.py</code> y un <code>INFORME.md</code> de una pagina con: sintoma si hubo algun fallo,
evidencia (los cuatro numeros del pipeline), causas, y la decision de diseno que eligen y por que
aguanta el proximo archivo distinto.</p>
<p>En cinco minutos de cierre, y sin abrir el codigo, explican por que el diseno que eligieron
resiste un cambio de requerimiento sin reescribir todo. Si ese cierre no es convincente, el
trabajo no esta terminado, por mas que los tests esten verdes.</p>
"""),
            ("verificar", """<p>Se verifica corriendo, en este orden: <code>pytest -q</code> verde, <code>python mutar.py</code> sin sobrevivientes, <code>python transformador.py reporte</code> con exit 0 sobre datos buenos y exit 2 sobre datos malos, y el informe con los cuatro numeros del pipeline.</p>
<p>El cierre de cinco minutos, sin abrir el codigo, no se verifica con nada mas que escucharlo: es la parte que el agente no puede hacer por ti.</p>"""),
        ],
        "quiz": [
            {"pregunta": "Por que la fase de modificacion es sin IA?",
             "opciones": ["Para que sea mas dificil y filtre mas gente",
                          "Para comprobar que el sistema construido con IA quedo en tus manos y no solo en las del agente",
                          "Porque la IA no sabe modificar codigo",
                          "Por una regla de Palantir que hay que copiar"],
             "correcta": 0,
             "explica": "La fase 2 puede producir un sistema que funciona. La fase 3 comprueba si ademas es mantenible por quien lo firmo."},
            {"pregunta": "El cierre de cinco minutos del examen, que mide?",
             "opciones": ["La velocidad de habla",
                          "Si puedes explicar el diseno y su comportamiento ante el proximo cambio sin leer el codigo",
                          "Si memorizaste la sintaxis",
                          "Nada, es un tramite"],
             "correcta": 1,
             "explica": "Es la prueba de que aprendiste el criterio, que es lo que no se puede delegar al agente. Si necesitas abrir el codigo para explicar por que tu diseno aguanta, no lo tienes."},
            {"pregunta": "Que pasa si entregas todo pero una mutacion sobrevive?",
             "opciones": [
                 "No importa, el codigo funciona",
                 "Se suma como punto extra",
                 "Baja la nota pero apruebas",
                 "Es rechazo directo: hay una regla del negocio que tu suite no comprueba"],
             "correcta": 2,
             "explica": "Una mutacion sobreviviente significa que tu verificacion tiene un hueco. El entregable puede estar bien hoy y romperse manana sin que nadie se entere, y eso es lo que el examen raciona."},
            {"pregunta": "En la fase 1, sin IA, que se evalua principalmente?",
             "opciones": [
                 "Que no uses computador",
                 "Que escribas rapido",
                 "El criterio: el contrato, la conversion, los casos de borde y como se comprueba",
                 "La memoria de la sintaxis"],
             "correcta": 3,
             "explica": "Sin IA se ve lo que la IA te estaba aportando: si el criterio faltaba, se nota de inmediato en los casos de borde y en la definicion de la comprobacion."},
            {"pregunta": "Que hace que el examen valga mas que un certificado de curso?",
             "opciones": [
                 "Que lo corrige un experto",
                 "Que es de un proveedor reconocido",
                 "Que es mas largo",
                 "Que cada criterio se puede comprobar con una salida real: exit code, mutaciones, cuadre de cifras"],
             "correcta": 1,
             "explica": "Un certificado de opcion multiple no prueba que alguien pueda entregar un sistema que no miente. Un exit code, una mutacion muerta y un cuadre de cifras si."},
        ],
    },
]
