# -*- coding: utf-8 -*-
"""
build_informe.py — Genera el informe final (Word) del curso Algoritmos y
Estructura de Datos sobre la plantilla de carátula del docente.

Entrada : plantilla_caratula.docx  + diag/*.png
Salida  : Informe_Final_Zenth_Academy.docx

Uso:  python build_informe.py
Solo usa la librería estándar (+ Pillow opcional para medir imágenes).
"""
import os
import re
import shutil
import struct
import zipfile
from xml.sax.saxutils import escape

BASE = os.path.dirname(os.path.abspath(__file__))
PLANTILLA = os.path.join(BASE, "plantilla_caratula.docx")
SALIDA = os.path.join(BASE, "Informe_Final_Zenth_Academy.docx")
DIAG = os.path.join(BASE, "diag")
REPO = os.path.abspath(os.path.join(BASE, "..", ".."))

ANCHO_TEXTO = 8931  # dxa: 11906 - 1701 - 1274
FONT = "Times New Roman"
BULLET_NUM = 900

# ---------------------------------------------------------------- helpers XML

def run(text, b=False, i=False, sz=24, font=FONT, color=None, hl=None, mono=False):
    rpr = f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/>'
    if b:
        rpr += "<w:b/><w:bCs/>"
    if i:
        rpr += "<w:i/><w:iCs/>"
    if color:
        rpr += f'<w:color w:val="{color}"/>'
    rpr += f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
    if hl:
        rpr += f'<w:highlight w:val="{hl}"/>'
    rpr += '<w:lang w:val="es-PE"/>'
    return f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def rich(text, **kw):
    """Convierte **negrita** y `código` en runs."""
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text):
        if not part:
            continue
        if part.startswith("**"):
            out.append(run(part[2:-2], b=True, **kw))
        elif part.startswith("`"):
            out.append(run(part[1:-1], font="Consolas", sz=kw.get("sz", 24) - 3))
        else:
            out.append(run(part, **kw))
    return "".join(out)


def para(content, jc="both", first=0, left=0, before=0, after=120, line=360,
         style=None, keep=False, num=None, extra_ppr=""):
    ppr = ""
    if style:
        ppr += f'<w:pStyle w:val="{style}"/>'
    if keep:
        ppr += "<w:keepNext/>"
    if num is not None:
        ppr += f'<w:numPr><w:ilvl w:val="{num}"/><w:numId w:val="{BULLET_NUM}"/></w:numPr>'
    ppr += f'<w:spacing w:before="{before}" w:after="{after}" w:line="{line}" w:lineRule="auto"/>'
    if first or left:
        ppr += f'<w:ind w:left="{left}" w:firstLine="{first}"/>'
    ppr += extra_ppr
    ppr += f'<w:jc w:val="{jc}"/>'
    return f"<w:p><w:pPr>{ppr}</w:pPr>{content}</w:p>"


def P(text, **kw):
    return para(rich(text), first=0, **kw)


def bullet(text, nivel=0):
    return para(rich(text), num=nivel, after=60, line=300)


def h1(text):
    rpr = (f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>'
           '<w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/>')
    return (f'<w:p><w:pPr><w:pStyle w:val="Heading1"/><w:pageBreakBefore/><w:rPr>{rpr}</w:rPr></w:pPr>'
            f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')


def h2(text):
    rpr = (f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>'
           '<w:b/><w:bCs/><w:caps w:val="0"/><w:sz w:val="24"/><w:szCs w:val="24"/>')
    return (f'<w:p><w:pPr><w:pStyle w:val="Heading2"/><w:spacing w:before="240" w:after="120"/>'
            f'<w:ind w:left="284"/><w:rPr>{rpr}</w:rPr></w:pPr>'
            f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')


def h3(text):
    rpr = (f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>'
           '<w:b/><w:bCs/><w:i/><w:smallCaps w:val="0"/><w:sz w:val="24"/><w:szCs w:val="24"/>')
    return (f'<w:p><w:pPr><w:pStyle w:val="Heading3"/><w:spacing w:before="200" w:after="80"/>'
            f'<w:ind w:left="567"/><w:rPr>{rpr}</w:rPr></w:pPr>'
            f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')


CONT = {"fig": 0, "tab": 0}


def caption(kind, text):
    CONT[kind] += 1
    label = "Figura" if kind == "fig" else "Tabla"
    return para(run(f"{label} {CONT[kind]}. ", b=True, sz=20) + run(text, i=True, sz=20),
                jc="center", after=200, line=240)


def fuente(text="Elaboración propia."):
    return para(run("Fuente: " + text, i=True, sz=18, color="595959"), jc="center", after=200, line=240)


def celda(content_xml, w, fill=None, vmerge=None):
    tcpr = f'<w:tcW w:w="{w}" w:type="dxa"/>'
    if fill:
        tcpr += f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>'
    tcpr += '<w:tcMar><w:top w:w="40" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/></w:tcMar>'
    return f"<w:tc><w:tcPr>{tcpr}</w:tcPr>{content_xml}</w:tc>"


def tabla(filas, anchos, header=True, sz=20):
    assert abs(sum(anchos) - ANCHO_TEXTO) < 5, sum(anchos)
    borde = '<w:{0} w:val="single" w:sz="4" w:space="0" w:color="7F7F7F"/>'
    bordes = "".join(borde.format(x) for x in ["top", "left", "bottom", "right", "insideH", "insideV"])
    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in anchos)
    xml = (f'<w:tbl><w:tblPr><w:tblW w:w="{ANCHO_TEXTO}" w:type="dxa"/><w:jc w:val="center"/>'
           f'<w:tblBorders>{bordes}</w:tblBorders><w:tblLayout w:type="fixed"/>'
           f'<w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar>'
           f'</w:tblPr><w:tblGrid>{grid}</w:tblGrid>')
    for k, fila in enumerate(filas):
        es_h = header and k == 0
        trpr = "<w:trPr><w:tblHeader/><w:cantSplit/></w:trPr>" if es_h else "<w:trPr><w:cantSplit/></w:trPr>"
        xml += f"<w:tr>{trpr}"
        for txt, w in zip(fila, anchos):
            parrafos = []
            for linea in str(txt).split("\n"):
                if es_h:
                    c = run(linea, b=True, sz=sz, color="FFFFFF")
                else:
                    c = rich(linea, sz=sz)
                parrafos.append(para(c, jc="center" if es_h else "left", after=0, line=240))
            xml += celda("".join(parrafos), w, fill="1F3864" if es_h else ("F2F2F2" if k % 2 == 0 else None))
        xml += "</w:tr>"
    xml += "</w:tbl>"
    return xml + para("", after=60, line=240)


def codigo(texto, titulo=None):
    lineas = texto.rstrip("\n").split("\n")
    ps = []
    for ln in lineas:
        ps.append(para(run(ln if ln else " ", font="Consolas", sz=16), jc="left", after=0, line=240))
    borde = '<w:{0} w:val="single" w:sz="4" w:space="0" w:color="A6A6A6"/>'
    bordes = "".join(borde.format(x) for x in ["top", "left", "bottom", "right"])
    xml = (f'<w:tbl><w:tblPr><w:tblW w:w="{ANCHO_TEXTO}" w:type="dxa"/><w:tblBorders>{bordes}</w:tblBorders>'
           f'<w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="80" w:type="dxa"/><w:left w:w="120" w:type="dxa"/>'
           f'<w:bottom w:w="80" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tblCellMar></w:tblPr>'
           f'<w:tblGrid><w:gridCol w:w="{ANCHO_TEXTO}"/></w:tblGrid><w:tr>'
           + celda("".join(ps), ANCHO_TEXTO, fill="F5F7FA") + "</w:tr></w:tbl>")
    pre = para(run(titulo, b=True, sz=20), jc="left", after=40, line=240, keep=True) if titulo else ""
    return pre + xml + para("", after=60, line=240)


def placeholder(texto):
    """Recuadro para que el autor pegue su captura."""
    bd = '<w:pBdr>' + "".join(
        f'<w:{x} w:val="dashed" w:sz="8" w:space="12" w:color="7F7F7F"/>' for x in ["top", "left", "bottom", "right"]
    ) + "</w:pBdr>"
    return para(run(f"[ Insertar captura: {texto} ]", i=True, sz=22, hl="yellow"),
                jc="center", before=240, after=240, line=1800, extra_ppr=bd)


IMAGENES = []  # (rid, nombre_archivo)


def png_size(path):
    with open(path, "rb") as f:
        f.read(16)
        w, h = struct.unpack(">II", f.read(8))
    return w, h


def imagen(nombre, ancho_cm=15.5):
    path = os.path.join(DIAG, nombre)
    w, h = png_size(path)
    cx = int(ancho_cm * 360000)
    cy = int(cx * h / w)
    max_cy = int(21.5 * 360000)
    if cy > max_cy:
        cy = max_cy
        cx = int(cy * w / h)
    n = len(IMAGENES) + 1
    rid = f"rIdInf{n}"
    IMAGENES.append((rid, nombre))
    pid = 100 + n
    draw = (
        f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{pid}" name="Imagen {pid}"/>'
        f'<wp:cNvGraphicFramePr><a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/></wp:cNvGraphicFramePr>'
        f'<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f'<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f'<pic:nvPicPr><pic:cNvPr id="{pid}" name="{nombre}"/><pic:cNvPicPr/></pic:nvPicPr>'
        f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
        f'</a:graphicData></a:graphic></wp:inline></w:drawing></w:r>'
    )
    return para(draw, jc="center", before=120, after=60, line=240, keep=True)


def leer(rel, desde=None, hasta=None):
    with open(os.path.join(REPO, rel), encoding="utf-8") as f:
        lineas = f.read().split("\n")
    a = (desde or 1) - 1
    b = hasta or len(lineas)
    return "\n".join(lineas[a:b])


# ---------------------------------------------------------------- contenido

TEMA = ("ZENTH ACADEMY: PLATAFORMA WEB DE GESTIÓN EDUCATIVA CON EVALUACIÓN "
        "EN LÍNEA Y CERTIFICADOS VERIFICABLES")

ESTRUCTURA_TOC = [
    (1, "1. ASPECTOS GENERALES"),
    (2, "1.1 Descripción del problema"),
    (2, "1.2 Objetivos de la Solución"),
    (2, "1.3 Gráfico AS IS/TO BE de la problemática"),
    (1, "2. DISEÑO DE LA APLICACIÓN"),
    (2, "2.1 Funcionalidad de la aplicación"),
    (2, "2.2 Pantalla (imágenes) de la solución"),
    (1, "3. DESARROLLO DE LA APLICACIÓN"),
    (2, "3.1 Estructura general de la aplicación (módulos y clases)"),
    (2, "3.2 Formularios del programa"),
    (1, "4. CONCLUSIONES Y RECOMENDACIONES"),
    (1, "BIBLIOGRAFÍAS"),
    (1, "ANEXOS"),
]


def contenido():
    x = []
    A = x.append

    # ============================================================ 1
    A(h1("1. ASPECTOS GENERALES"))
    A(h2("1.1 Descripción del problema"))
    A(P("En muchas instituciones educativas, academias y en el trabajo de docentes independientes, "
        "la gestión de la enseñanza todavía se apoya en herramientas dispersas: el material se reparte por "
        "WhatsApp, correo electrónico o memorias USB; la lista de alumnos y sus notas se lleva en hojas de "
        "Excel; los exámenes se imprimen, se aplican en papel y se corrigen a mano; y las constancias o "
        "certificados se elaboran en Word sin ningún mecanismo que permita comprobar su autenticidad."))
    A(P("Este modo de trabajo genera problemas concretos:"))
    for t in [
        "**Información dispersa y duplicada:** el mismo alumno aparece varias veces con datos distintos y el material circula en versiones diferentes.",
        "**Alto costo de tiempo en la evaluación:** corregir y promediar manualmente consume horas y es propenso a errores de cálculo.",
        "**Falta de control en los exámenes:** no hay límite de tiempo real, control de intentos ni registro de conductas sospechosas.",
        "**Certificados falsificables:** un documento editable puede alterarse y un tercero (empresa o institución) no tiene forma de verificarlo.",
        "**Poca retroalimentación:** el estudiante no conoce su avance ni sus notas hasta el final del curso.",
        "**Seguridad y privacidad débiles:** datos personales (DNI, correo, notas) compartidos en archivos sin control de acceso.",
    ]:
        A(bullet(t))
    A(P("Ante esta problemática se plantea **Zenth Academy**, una plataforma web de gestión del aprendizaje "
        "(LMS, *Learning Management System*) que centraliza en un solo lugar la creación de cursos, la entrega "
        "de contenidos, la evaluación en línea con calificación automática, el seguimiento del progreso y la "
        "emisión de certificados con firma digital verificable."))

    A(h2("1.2 Objetivos de la Solución"))
    A(h3("Objetivo general"))
    A(P("Desarrollar una aplicación web multi-rol (administrador, docente y estudiante) que automatice la "
        "gestión de cursos, la evaluación y la certificación académica, aplicando programación orientada a "
        "objetos, estructuras de datos y control de excepciones para garantizar resultados exactos y una "
        "operación sin interrupciones."))
    A(h3("Objetivos específicos"))
    for t in [
        "Permitir al docente crear cursos estructurados en módulos y lecciones (video, texto, material descargable y examen), con bloqueo secuencial del avance.",
        "Implementar exámenes en línea con límite de tiempo, número de intentos, varios tipos de pregunta y detección de cambio de pestaña.",
        "Calcular automáticamente la calificación de cada examen (puntaje obtenido sobre puntaje total, en porcentaje) y registrar el detalle por pregunta.",
        "Emitir certificados en PDF con un código único y una firma HMAC-SHA256 que cualquier persona pueda validar públicamente.",
        "Unificar el registro de alumnos (identificados por DNI) con su ficha de cursos, notas y certificados, exportable a CSV.",
        "Proteger el acceso mediante autenticación JWT, roles, bloqueo por intentos fallidos de inicio de sesión y cabeceras de seguridad.",
        "Mostrar mensajes claros al usuario en cada validación y ante cualquier excepción, sin que la aplicación se detenga.",
    ]:
        A(bullet(t))

    A(h2("1.3 Gráfico AS IS/TO BE de la problemática"))
    A(P(f"La Figura {CONT['fig'] + 1} contrasta el proceso actual (AS IS) con el proceso propuesto (TO BE) una vez implementada la plataforma."))
    A(imagen("asis_tobe.png", 15.5))
    A(caption("fig", "Gráfico AS IS / TO BE de la gestión de la enseñanza y evaluación"))
    A(fuente())
    A(tabla([
        ["Proceso", "AS IS (situación actual)", "TO BE (con Zenth Academy)"],
        ["Distribución de material", "WhatsApp, correo, USB", "Lecciones del curso y enlaces/QR públicos"],
        ["Registro de alumnos", "Hojas de Excel duplicadas", "Directorio unificado por DNI, exportable a CSV"],
        ["Evaluación", "Examen impreso, sin control de tiempo", "Examen en línea con temporizador, intentos y antitrampa"],
        ["Calificación", "Manual, con errores de cálculo", "Automática y exacta al entregar"],
        ["Certificación", "Documento editable sin validación", "PDF con código y firma HMAC verificable en línea"],
        ["Seguimiento", "Al final del curso", "Progreso por lección en tiempo real"],
    ], [2200, 3200, 3531]))
    A(caption("tab", "Comparación AS IS / TO BE por proceso"))

    # ============================================================ 2
    A(h1("2. DISEÑO DE LA APLICACIÓN"))
    A(h2("2.1 Funcionalidad de la aplicación"))
    A(P("Zenth Academy es una aplicación web cliente-servidor. El usuario interactúa con una interfaz "
        "construida en **React**, que se comunica mediante una API REST con un servidor desarrollado en "
        "**Python (FastAPI)**; los datos se almacenan en **PostgreSQL**. La aplicación distingue tres roles, "
        "cada uno con su propio panel y permisos:"))
    A(tabla([
        ["Rol", "Funciones principales"],
        ["Administrador", "Gestiona usuarios y roles, aprueba solicitudes para ser docente, supervisa cursos y exámenes, consulta estadísticas y configura la plataforma."],
        ["Docente", "Crea y publica cursos, organiza módulos y lecciones, crea exámenes, gestiona alumnos y calificaciones, emite certificados, comparte materiales con QR y modera el foro."],
        ["Estudiante", "Se registra, se inscribe en cursos, avanza lección por lección, rinde exámenes, consulta sus notas e historial y descarga sus certificados."],
        ["Público (sin sesión)", "Explora el catálogo, valida certificados por código, accede a material compartido y responde exámenes por enlace público."],
    ], [2200, 6731]))
    A(caption("tab", "Roles del sistema y sus funciones"))

    A(h3("Módulos funcionales"))
    A(tabla([
        ["Módulo", "Descripción", "Rol"],
        ["Autenticación", "Registro, inicio de sesión con correo/contraseña, Google o passkey (huella / Windows Hello), renovación de token y cambio de contraseña.", "Todos"],
        ["Cursos", "Catálogo, creación y edición de cursos con módulos y lecciones (video, texto, material, examen), bloqueo secuencial, inscripciones y progreso.", "Docente / Estudiante"],
        ["Exámenes", "Creador de exámenes con varios tipos de pregunta, temporizador, intentos, barajado de preguntas, detección de trampa y calificación automática.", "Docente / Estudiante"],
        ["Alumnos", "Directorio unificado, carga masiva, ficha trazable con cursos, exámenes y certificados; exportación CSV.", "Docente / Admin"],
        ["Certificados", "Generación de PDF con plantillas, código único y firma HMAC; validación pública.", "Docente / Estudiante / Público"],
        ["Materiales y Compartir", "Biblioteca de archivos del docente y salas con código QR para compartir sin necesidad de iniciar sesión.", "Docente / Público"],
        ["Comunidad", "Foro por curso con respuestas anidadas y \"me gusta\"; comentarios por lección; pizarra colaborativa.", "Docente / Estudiante"],
        ["Administración", "Usuarios, solicitudes de docente, cupones, analítica y configuración general.", "Admin"],
    ], [1900, 5131, 1900]))
    A(caption("tab", "Módulos funcionales de la aplicación"))

    A(h3("Proceso principal: rendir y calificar un examen"))
    A(P(f"La Figura {CONT['fig'] + 1} muestra el flujo del proceso más representativo del sistema. En él se observan las "
        "estructuras **condicionales** (validaciones de acceso, intentos y tiempo), **repetitivas** (recorrido "
        "de cada pregunta) y el **manejo de excepciones** durante el cálculo de la nota."))
    A(imagen("flujo_examen.png", 11.5))
    A(caption("fig", "Diagrama de flujo del proceso de rendir y calificar un examen"))
    A(fuente())
    A(P("La calificación se obtiene con la fórmula:"))
    A(para(run("calificación (%) = (puntos obtenidos ÷ puntos totales) × 100", b=True, sz=24), jc="center", after=160))
    A(P("Las preguntas de tipo ensayo y encuesta (Likert, estrellas, escala numérica) no suman al puntaje total "
        "porque no se califican automáticamente. En las preguntas de verdadero/falso, relacionar y completar "
        "se otorga **puntaje parcial** proporcional a los aciertos. Por ejemplo, si un examen tiene 10 puntos "
        "posibles y el alumno obtiene 7,5 puntos, su calificación es 7,5 ÷ 10 × 100 = **75 %**."))

    A(h3("Validaciones y mensajes al usuario"))
    A(tabla([
        ["Situación", "Validación", "Mensaje / comportamiento"],
        ["Inicio de sesión fallido", "Credenciales incorrectas; 5 intentos fallidos bloquean 15 minutos", "\"Credenciales incorrectas\" / aviso de bloqueo temporal (HTTP 429)"],
        ["Registro", "Correo válido y único, contraseña de 6 caracteres como mínimo", "Indica el campo con error antes de enviar"],
        ["Acceso a examen", "Inscripción en el curso y examen publicado", "Acceso denegado con explicación (HTTP 403)"],
        ["Intentos agotados", "intentos usados ≥ intentos permitidos", "Aviso de máximo de intentos alcanzado"],
        ["Tiempo agotado", "Hora actual > expira_en", "Entrega automática y aviso al alumno"],
        ["Cambio de pestaña", "Evento de visibilidad del navegador", "Ventana de advertencia; se registra la violación"],
        ["Archivo subido", "Extensión permitida y tamaño ≤ 5 MB", "Mensaje con el motivo del rechazo"],
        ["Certificado inválido", "Firma HMAC no coincide o código inexistente", "\"Certificado no válido\" en la página de validación"],
        ["Error interno", "Cualquier excepción no prevista", "Mensaje genérico al usuario; el detalle queda en el log del servidor"],
    ], [2100, 3300, 3531]))
    A(caption("tab", "Validaciones principales y mensajes mostrados"))

    A(h2("2.2 Pantalla (imágenes) de la solución"))
    A(P("A continuación se presentan las pantallas principales de la aplicación en ejecución."))
    for t in [
        "Página de inicio y catálogo de cursos",
        "Inicio de sesión (correo, Google y passkey)",
        "Panel del docente (dashboard)",
        "Creador de curso: módulos y lecciones",
        "Creador de examen: tipos de pregunta y configuración",
        "Examen en curso: temporizador y navegador de preguntas",
        "Resultado del examen con detalle por pregunta",
        "Vista del curso para el estudiante con su progreso",
        "Certificado generado en PDF",
        "Validación pública de certificado",
        "Compartir material con código QR",
        "Panel del administrador: solicitudes de docente",
    ]:
        A(placeholder(t))
        A(caption("fig", t))

    # ============================================================ 3
    A(h1("3. DESARROLLO DE LA APLICACIÓN"))
    A(h2("3.1 Estructura general de la aplicación (módulos y clases)"))
    A(h3("Arquitectura"))
    A(P("La aplicación sigue una **arquitectura en capas**: presentación (frontend), lógica de negocio "
        "(backend) y datos. Cada capa tiene una responsabilidad única y se comunica solo con la capa vecina, "
        "lo que facilita el mantenimiento y las pruebas."))
    A(imagen("arquitectura.png", 15.5))
    A(caption("fig", "Arquitectura en capas de Zenth Academy"))
    A(fuente())
    A(tabla([
        ["Capa", "Tecnología", "Responsabilidad"],
        ["Presentación", "React 19, Vite, Tailwind CSS, React Router 7", "Interfaz por rol, formularios, validaciones de cliente"],
        ["Negocio", "Python 3.11+, FastAPI, Pydantic", "API REST /api/v1, reglas de negocio, seguridad"],
        ["Persistencia", "SQLAlchemy 2.x (ORM)", "Mapeo objeto-relacional de las entidades"],
        ["Datos", "PostgreSQL (Supabase) / SQLite en pruebas", "Almacenamiento; JSON para estructuras flexibles"],
        ["Calidad", "pytest, Vitest, ESLint, GitHub Actions", "Pruebas automáticas e integración continua"],
    ], [1800, 3400, 3731]))
    A(caption("tab", "Tecnologías por capa"))

    A(h3("Organización en paquetes"))
    A(P("El código está organizado en carpetas (paquetes) según su rol dentro del programa:"))
    A(codigo(
        "Zenth Academy/\n"
        "├── back/                    Servidor (Python / FastAPI)\n"
        "│   ├── app/\n"
        "│   │   ├── main.py          Punto de entrada: crea la app y registra routers\n"
        "│   │   ├── config.py        Clase Settings (variables de entorno)\n"
        "│   │   ├── database.py      Motor, sesión y clase Base del ORM\n"
        "│   │   ├── models/          Clases de dominio (Usuario, Curso, Examen, ...)\n"
        "│   │   ├── schemas/         Clases de validación de entrada/salida (Pydantic)\n"
        "│   │   ├── api/             Controladores REST por módulo\n"
        "│   │   ├── services/        Lógica de negocio: calificación y excepciones\n"
        "│   │   ├── core/            Seguridad, permisos, firma HMAC, middleware\n"
        "│   │   └── utils/           Utilidades comunes\n"
        "│   └── tests/               Pruebas automáticas (pytest)\n"
        "├── front/                   Cliente (React)\n"
        "│   └── src/\n"
        "│       ├── pages/           Pantallas por rol\n"
        "│       ├── components/      Componentes por módulo (cursos, examenes, ...)\n"
        "│       ├── services/        Clientes de la API\n"
        "│       └── context/ hooks/  Estado de sesión y lógica reutilizable\n"
        "├── supabase/                Esquema SQL de la base de datos\n"
        "└── docs/                    Manuales del sistema, docentes y alumnos",
        "Estructura de carpetas del proyecto"))
    A(tabla([
        ["Paquete", "Contenido", "Ejemplos"],
        ["services/", "Lógica de negocio reutilizable con clases propias", "CalificadorPregunta y subclases, CalculadoraNotas, ZenthError y subclases"],
        ["models/", "23 clases de dominio mapeadas a tablas", "Usuario, Curso, Examen, Pregunta, ResultadoExamen, Certificado, Alumno"],
        ["schemas/", "Clases Pydantic que validan los datos que entran y salen", "AlumnoCreate, LoginRequest, TokenResponse"],
        ["api/", "21 routers (controladores) agrupados por módulo", "auth.py, cursos.py, examenes.py, certificados.py"],
        ["core/", "Servicios transversales de seguridad", "security.py, dependencies.py, certificado_firma.py, login_attempts.py"],
        ["front/src/services/", "Una clase/objeto cliente por módulo de la API", "cursosService, examenesService, authService"],
        ["front/src/components/", "Componentes reutilizables por módulo", "CreadorExamen, ExamenActivo, Temporizador, GenerarCertificado"],
    ], [2100, 3300, 3531]))
    A(caption("tab", "Paquetes principales y su contenido"))

    A(h3("Diagrama de clases"))
    A(P(f"La Figura {CONT['fig'] + 1} resume las clases principales, sus atributos, métodos y relaciones de herencia y composición."))
    A(imagen("clases.png", 16))
    A(caption("fig", "Diagrama de clases principales"))
    A(fuente())

    A(h3("Aplicación de la Programación Orientada a Objetos"))
    A(P("La lógica central de calificación y el manejo de errores del dominio se implementaron en el paquete "
        "`app/services/` aplicando los pilares de la POO. La Tabla siguiente resume dónde se aplica cada concepto."))
    A(tabla([
        ["Concepto", "Dónde se aplica", "Archivo"],
        ["Clases y objetos", "Cada entidad del negocio es una clase; cada registro, un objeto", "models/*.py"],
        ["Abstracción", "Clase abstracta CalificadorPregunta (ABC) con el método abstracto _evaluar()", "services/calificacion.py"],
        ["Herencia", "8 calificadores heredan de CalificadorPregunta; 9 excepciones heredan de ZenthError → HTTPException; modelos heredan de Base", "services/, models/"],
        ["Encapsulamiento", "Atributos privados (__total_puntos, __puntos_obtenidos…) leídos solo mediante @property", "services/calificacion.py"],
        ["Sobreescritura", "_evaluar() en cada calificador; __init__ y __str__ en ZenthError; dispatch() en el middleware", "services/, core/"],
        ["Sobrecarga", "registrar() con @singledispatchmethod (objeto o lista) y operadores +, <, ==, len()", "services/calificacion.py"],
        ["Polimorfismo", "FabricaCalificadores devuelve el calificador según el tipo; todos responden a calificar()", "services/calificacion.py"],
    ], [1800, 4831, 2300], sz=18))
    A(caption("tab", "Conceptos de POO aplicados en el proyecto"))

    A(P("**Abstracción, herencia y sobreescritura (patrón Strategy).** La clase abstracta `CalificadorPregunta` "
        "define el algoritmo común en el método plantilla `calificar()`: obtiene los puntos de la pregunta, "
        "llama a `_evaluar()` y captura cualquier dato inválido. `_evaluar()` es abstracto: cada tipo de "
        "pregunta lo **sobrescribe** con su propia regla en una subclase. Así, agregar un tipo nuevo de pregunta "
        "consiste en crear una clase, sin modificar las existentes."))
    A(codigo(
        "class CalificadorPregunta(ABC):\n"
        "    calificable: bool = True\n\n"
        "    def calificar(self, indice, pregunta, respuesta, mapping=None) -> ResultadoPregunta:\n"
        "        \"\"\"Método plantilla: obtiene los puntos y delega la regla en _evaluar.\"\"\"\n"
        "        if not self.calificable:\n"
        "            return ResultadoPregunta(indice, pregunta.tipo, 0, 0, None, calificable=False)\n"
        "        pts = pregunta.puntos if pregunta.puntos is not None else 0\n"
        "        try:\n"
        "            obtenidos, correcta = self._evaluar(pregunta, respuesta, pts, mapping or {})\n"
        "        except (ValueError, TypeError, KeyError, AttributeError):\n"
        "            obtenidos, correcta = 0, False      # dato inválido: 0 puntos, el examen sigue\n"
        "        return ResultadoPregunta(indice, pregunta.tipo, pts, obtenidos, correcta)\n\n"
        "    @abstractmethod\n"
        "    def _evaluar(self, pregunta, respuesta, pts, mapping) -> Tuple[float, bool]:\n"
        "        \"\"\"Devuelve (puntos obtenidos, ¿totalmente correcta?).\"\"\"\n\n\n"
        "class CalificadorOpcionMultiple(CalificadorPregunta):\n"
        "    def _evaluar(self, pregunta, respuesta, pts, mapping):     # sobreescritura\n"
        "        if respuesta is not None and pregunta.respuesta_correcta is not None:\n"
        "            if int(respuesta) == int(pregunta.respuesta_correcta):\n"
        "                return pts, True\n"
        "        return 0, False",
        "Clase abstracta y subclase — back/app/services/calificacion.py"))
    A(P("**Polimorfismo.** `FabricaCalificadores.obtener(tipo)` devuelve el objeto adecuado y el código que "
        "califica el examen no necesita saber de qué tipo es cada pregunta: todos los calificadores responden "
        "al mismo mensaje `calificar()`."))
    A(codigo(
        "def calificar_examen(preguntas, respuestas_alumno, mappings=None) -> CalculadoraNotas:\n"
        "    mappings = mappings or {}\n"
        "    calculadora = CalculadoraNotas()\n"
        "    for i, pregunta in enumerate(preguntas):\n"
        "        calificador = FabricaCalificadores.obtener(pregunta.tipo)   # polimorfismo\n"
        "        respuesta = respuestas_alumno.get(str(i))\n"
        "        calculadora.registrar(calificador.calificar(i, pregunta, respuesta, mappings.get(i, {})))\n"
        "    return calculadora",
        "Uso polimórfico de los calificadores — back/app/services/calificacion.py"))
    A(P("**Encapsulamiento.** `CalculadoraNotas` guarda sus acumuladores en atributos privados (prefijo `__`, que "
        "Python oculta mediante *name mangling*) y solo los expone como propiedades de lectura. Nadie puede "
        "modificar la nota desde fuera: `calc.calificacion = 100` lanza `AttributeError`."))
    A(P("**Sobrecarga.** Python no admite dos métodos con el mismo nombre y distinta firma, pero ofrece "
        "`@singledispatchmethod`, que elige la implementación según el tipo del argumento: `registrar()` acepta "
        "un `ResultadoPregunta` o una lista de ellos. Además se **sobrecargan operadores**: `+` une dos "
        "calculadoras, `<` y `==` comparan por calificación (lo que permite obtener el mejor intento con `max()`) "
        "y `len()` devuelve el número de preguntas registradas."))
    A(codigo(
        "class CalculadoraNotas:\n"
        "    def __init__(self):\n"
        "        self.__total_puntos = 0              # atributos privados\n"
        "        self.__puntos_obtenidos = 0\n"
        "        self.__correctas = 0\n"
        "        self.__detalle = []\n\n"
        "    @singledispatchmethod\n"
        "    def registrar(self, resultado):\n"
        "        raise TypeError(f\"No se puede registrar un objeto de tipo {type(resultado).__name__}\")\n\n"
        "    @registrar.register(ResultadoPregunta)   # sobrecarga 1: un resultado\n"
        "    def _(self, resultado):\n"
        "        self.__detalle.append(resultado)\n"
        "        if resultado.calificable:\n"
        "            self.__total_puntos += resultado.puntos\n"
        "            self.__puntos_obtenidos += resultado.obtenidos\n"
        "            if resultado.correcta:\n"
        "                self.__correctas += 1\n"
        "        return self\n\n"
        "    @registrar.register(list)                # sobrecarga 2: varios resultados\n"
        "    def _(self, resultados):\n"
        "        for r in resultados:\n"
        "            self.registrar(r)\n"
        "        return self\n\n"
        "    @property\n"
        "    def calificacion(self) -> float:         # encapsulamiento: solo lectura\n"
        "        if self.__total_puntos > 0:\n"
        "            return round(self.__puntos_obtenidos / self.__total_puntos * 100, 2)\n"
        "        return 0\n\n"
        "    def __add__(self, otra):                 # sobrecarga del operador +\n"
        "        return CalculadoraNotas().registrar(list(self.__detalle) + list(otra.__detalle))\n\n"
        "    def __lt__(self, otra):                  # sobrecarga del operador <\n"
        "        return self.calificacion < otra.calificacion",
        "Encapsulamiento y sobrecarga — back/app/services/calificacion.py (extracto)"))
    A(P("**Jerarquía de excepciones propias.** `ZenthError` hereda de `HTTPException` y **sobrescribe** su "
        "constructor para fijar el código HTTP y el mensaje según la subclase. Así, el código de negocio expresa "
        "el error con un nombre claro (`raise ExamenNoEncontradoError()`), FastAPI lo convierte en la respuesta "
        "correcta y el usuario recibe un mensaje comprensible. Las excepciones reemplazan 26 respuestas de error del "
        "módulo de exámenes y la del control de intentos de inicio de sesión."))
    A(codigo(
        "class ZenthError(HTTPException):\n"
        "    codigo_http: int = status.HTTP_400_BAD_REQUEST\n"
        "    mensaje_defecto: str = \"No se pudo completar la operación\"\n\n"
        "    def __init__(self, mensaje: Optional[str] = None):\n"
        "        super().__init__(status_code=self.codigo_http, detail=mensaje or self.mensaje_defecto)\n\n"
        "    def __str__(self) -> str:\n"
        "        return f\"[{self.status_code}] {self.detail}\"\n\n\n"
        "class RecursoNoEncontradoError(ZenthError):\n"
        "    codigo_http = status.HTTP_404_NOT_FOUND\n"
        "    mensaje_defecto = \"Recurso no encontrado\"\n\n\n"
        "class ExamenNoEncontradoError(RecursoNoEncontradoError):\n"
        "    mensaje_defecto = \"Examen no encontrado\"\n\n\n"
        "class IntentosAgotadosError(ReglaExamenError):\n"
        "    mensaje_defecto = \"Límite de intentos alcanzado\"\n\n"
        "# Uso en back/app/api/examenes.py\n"
        "if intentos_actuales >= examen.intentos_permitidos:\n"
        "    raise IntentosAgotadosError()",
        "Excepciones del dominio — back/app/services/excepciones.py"))
    A(P("**Otros ejemplos en el proyecto.** Los modelos heredan de `Base` y sobrescriben `__str__`/`__repr__` "
        "(por ejemplo `Alumno`); `SecurityHeadersMiddleware` hereda de `BaseHTTPMiddleware`, invoca "
        "`super().__init__(app)` y sobrescribe `dispatch()`; los esquemas `AlumnoCreate` y `AlumnoResponse` "
        "heredan de `AlumnoBase`; y los servicios del frontend abstraen las peticiones HTTP detrás de métodos "
        "como `obtenerCursos()`."))

    A(h3("Estructuras de control y manejo de excepciones"))
    A(P("Las tres estructuras de control aparecen en la calificación: **secuencial** (inicializar la calculadora, "
        "registrar y devolver el resultado), **repetitiva** (el bucle `for` de `calificar_examen()` recorre cada "
        "pregunta y los generadores `sum(1 for ...)` cuentan los aciertos) y **condicional** (`if` en cada "
        "`_evaluar()` según la respuesta). Ejemplo de puntaje parcial en verdadero/falso:"))
    A(codigo(
        "class CalificadorVerdaderoFalso(CalificadorPregunta):\n"
        "    def _evaluar(self, pregunta, respuesta, pts, mapping):\n"
        "        afirmaciones = pregunta.afirmaciones\n"
        "        if isinstance(respuesta, list) and afirmaciones and len(afirmaciones) > 0:   # condicional\n"
        "            correctas = sum(1 for j, af in enumerate(afirmaciones)                 # repetitiva\n"
        "                            if j < len(respuesta) and respuesta[j] == af.get('esVerdadero', False))\n"
        "            return self._proporcional(correctas, len(afirmaciones), pts)\n"
        "        return 0, False\n\n"
        "    # _proporcional(): round(correctas / total * pts, 2), correctas == total",
        "Estructuras de control — back/app/services/calificacion.py"))
    A(P("El **manejo de excepciones** se aplica en dos sentidos. Se **capturan** los errores de datos en el "
        "método plantilla `calificar()` (un dato mal formado vale 0 puntos y el examen continúa) y en la "
        "función centralizada `error_interno()`, que registra el detalle técnico y devuelve un mensaje "
        "comprensible. Y se **lanzan** excepciones propias para informar al usuario: por ejemplo, tras 5 "
        "intentos fallidos de inicio de sesión se lanza `LoginBloqueadoError` (HTTP 429)."))
    A(codigo(
        "def check_login_allowed(identifier: str):\n"
        "    status_check = is_blocked(identifier)\n"
        "    if status_check[\"blocked\"]:\n"
        "        raise LoginBloqueadoError(status_check[\"message\"])",
        "Lanzamiento de una excepción propia — back/app/core/login_attempts.py"))

    A(h3("Algoritmos y estructuras de datos utilizados"))
    A(tabla([
        ["Estructura / algoritmo", "Uso en la aplicación"],
        ["Listas (arreglos dinámicos)", "Preguntas de un examen, lecciones de un módulo, resultados de un alumno."],
        ["Diccionarios (tablas hash)", "Respuestas del alumno indexadas por número de pregunta; acceso en tiempo O(1)."],
        ["Árbol jerárquico (JSON)", "Curso → módulos → lecciones → bloques; se recorre para calcular el progreso y aplicar el bloqueo secuencial."],
        ["Búsqueda del máximo", "Se obtiene la mejor nota de un alumno entre todos sus intentos válidos con max()."],
        ["Filtrado", "Se descartan los intentos marcados como TRAMPA antes de calcular la nota."],
        ["Barajado y des-barajado", "Las preguntas y columnas se presentan en orden aleatorio y se reordenan con un mapa de índices al calificar."],
        ["Hash criptográfico (HMAC-SHA256)", "Firma de certificados; la verificación compara la firma en tiempo constante."],
        ["Contador con ventana de tiempo", "Registro de intentos de inicio de sesión fallidos para bloquear ataques de fuerza bruta."],
    ], [2900, 6031]))
    A(caption("tab", "Estructuras de datos y algoritmos aplicados"))

    A(h3("Nomenclatura y documentación"))
    A(P("Se emplea una nomenclatura uniforme en español: **PascalCase** para las clases (`ResultadoExamen`), "
        "**snake_case** para funciones y variables en Python (`calcular_resultado`, `total_puntos`), "
        "**camelCase** en JavaScript (`obtenerCursos`) y MAYÚSCULAS para constantes y estados (`PUBLICADO`, "
        "`EN_CURSO`). El código está documentado con *docstrings* que explican el propósito, los parámetros "
        "y las excepciones de cada función, y con comentarios en los puntos críticos. Además, el sistema cuenta "
        "con tres manuales (técnico, para docentes y para alumnos) y con pruebas automáticas: 521 pruebas en el "
        "backend (pytest), 22 de ellas dedicadas a las clases de POO, y 84 en el frontend (Vitest), que se ejecutan en cada cambio mediante integración continua."))

    A(h2("3.2 Formularios del programa"))
    A(P("Los formularios son las pantallas donde el usuario ingresa datos. Cada uno valida la información "
        "en el navegador antes de enviarla y el servidor la vuelve a validar con los esquemas Pydantic."))
    A(tabla([
        ["Formulario", "Componente", "Datos que solicita", "Validaciones"],
        ["Inicio de sesión", "Home.jsx", "Correo, contraseña (o Google / passkey)", "Campos obligatorios; bloqueo tras 5 intentos"],
        ["Registro", "Registro.jsx", "Nombres, apellidos, correo, contraseña", "Correo único y válido; contraseña ≥ 6 caracteres"],
        ["Solicitud de docente", "ModalSolicitudDocente.jsx", "Especialidad, institución, años y detalle de experiencia, motivación, portafolio", "Especialidad obligatoria; queda en estado pendiente hasta que el admin la revise"],
        ["Crear / editar curso", "CreadorCurso.jsx", "Título, descripción, categoría, nivel, precio, imagen, módulos y lecciones", "Título obligatorio; precio ≥ 0; imagen con formato y tamaño permitidos"],
        ["Contenido de lección", "EditorTexto.jsx", "Texto enriquecido, URL de video, archivos", "URL de YouTube válida; archivos ≤ 5 MB"],
        ["Crear examen", "CreadorExamen.jsx", "Título, tiempo límite, intentos, puntaje de aprobación, preguntas y respuestas", "Al menos una pregunta; puntos ≥ 0; respuesta correcta definida"],
        ["Rendir examen", "ExamenActivo.jsx", "Respuestas a cada pregunta", "Temporizador; confirmación antes de entregar; preguntas sin responder resaltadas"],
        ["Registro de alumnos", "CargarAlumnos.jsx", "Nombres, apellidos, DNI, correo, grado (manual o archivo)", "DNI único; formato de archivo válido"],
        ["Generar certificado", "GenerarCertificado.jsx", "Alumno, curso, plantilla", "Nota mínima del curso alcanzada"],
        ["Validar certificado", "ValidarCertificado.jsx", "Código del certificado", "Código existente y firma HMAC correcta"],
        ["Configuración / perfil", "ConfiguracionPage.jsx", "Datos personales, foto, contraseña, passkeys", "Contraseña actual correcta; nueva contraseña ≥ 6 caracteres"],
    ], [1700, 2000, 2700, 2531], sz=18))
    A(caption("tab", "Formularios del programa"))

    # ============================================================ 4
    A(h1("4. CONCLUSIONES Y RECOMENDACIONES"))
    A(h3("Conclusiones"))
    for t in [
        "Se desarrolló una plataforma web que centraliza la gestión de cursos, evaluaciones y certificados, reemplazando un proceso disperso en WhatsApp, Excel y papel por un flujo único, trazable y accesible desde cualquier dispositivo.",
        "La Programación Orientada a Objetos permitió organizar más de 200 clases en paquetes con responsabilidades claras. En particular, el patrón Strategy (una clase abstracta y una subclase por tipo de pregunta) hace que agregar un nuevo tipo de pregunta solo requiera crear una clase, sin modificar el código existente.",
        "El uso de estructuras de control y del manejo de excepciones en la calificación automática garantiza resultados exactos: cada pregunta se evalúa de forma independiente y un dato inválido no interrumpe el examen ni produce notas erróneas.",
        "El uso adecuado de estructuras de datos (diccionarios para acceder a las respuestas en tiempo constante, listas, árboles JSON para la jerarquía del curso) y de algoritmos de búsqueda y filtrado hizo eficiente el cálculo del progreso y de la mejor nota.",
        "La firma HMAC-SHA256 de los certificados resolvió el problema de la falsificación: cualquier persona puede verificar en línea que un certificado es auténtico y no fue alterado.",
        "Las pruebas automáticas (más de 600 casos entre backend y frontend) y la integración continua permitieron detectar y corregir errores antes de publicar, asegurando que la aplicación funcione sin interrupciones.",
    ]:
        A(bullet(t))
    A(h3("Recomendaciones"))
    for t in [
        "Continuar migrando a la capa de servicios la lógica que aún vive en los controladores (inscripciones, progreso del curso, emisión de certificados), siguiendo el modelo aplicado en la calificación.",
        "Extender la jerarquía de excepciones propias al resto de módulos (cursos, alumnos, certificados) para unificar los mensajes de error.",
        "Implementar notificaciones en tiempo real (WebSocket) y una aplicación móvil para mejorar la comunicación entre docentes y estudiantes.",
        "Contratar un plan de base de datos con copias de seguridad automáticas y monitoreo antes de usar la plataforma con instituciones reales.",
        "Capacitar a los docentes con los manuales incluidos y recoger su retroalimentación para priorizar nuevas funciones.",
    ]:
        A(bullet(t))

    # ============================================================ Bibliografía
    A(h1("BIBLIOGRAFÍAS"))
    refs = [
        "Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to algorithms (4.ª ed.). MIT Press.",
        "Joyanes Aguilar, L. (2020). Fundamentos de programación: algoritmos, estructura de datos y objetos (5.ª ed.). McGraw-Hill.",
        "Sommerville, I. (2011). Ingeniería de software (9.ª ed.). Pearson Educación.",
        "Lutz, M. (2013). Learning Python (5.ª ed.). O'Reilly Media.",
        "Python Software Foundation. (2025). Documentación de Python 3: clases. https://docs.python.org/es/3/tutorial/classes.html",
        "Ramírez, S. (2025). FastAPI documentation. https://fastapi.tiangolo.com/",
        "SQLAlchemy. (2025). SQLAlchemy 2.0 documentation. https://docs.sqlalchemy.org/en/20/",
        "Pydantic. (2025). Pydantic documentation. https://docs.pydantic.dev/",
        "Meta Open Source. (2025). React documentation. https://react.dev/",
        "The PostgreSQL Global Development Group. (2025). PostgreSQL documentation. https://www.postgresql.org/docs/",
        "Krawczyk, H., Bellare, M., & Canetti, R. (1997). HMAC: Keyed-hashing for message authentication (RFC 2104). IETF. https://www.rfc-editor.org/rfc/rfc2104",
        "Jones, M., Bradley, J., & Sakimura, N. (2015). JSON Web Token (JWT) (RFC 7519). IETF. https://www.rfc-editor.org/rfc/rfc7519",
    ]
    for t in refs:
        A(para(run(t), jc="left", left=567, first=-567, after=120, line=300))

    # ============================================================ Anexos
    A(h1("ANEXOS"))
    A(h3("Anexo A. Foto del participante"))
    A(placeholder("foto de Jesús Martín Marroquín Torres"))
    A(caption("fig", "Integrante del proyecto: Jesús Martín Marroquín Torres"))

    A(h3("Anexo B. Pantallas de ejecución"))
    A(P("Capturas adicionales del sistema en funcionamiento (pruebas, consola del servidor, flujo completo)."))
    A(placeholder("ejecución de las pruebas automáticas (pytest)"))
    A(caption("fig", "Ejecución de las pruebas automáticas del backend"))
    A(placeholder("servidor en ejecución / documentación interactiva de la API (/docs)"))
    A(caption("fig", "Documentación interactiva de la API"))

    A(h3("Anexo C. Diagramas"))
    A(P("Los diagramas del informe (AS IS/TO BE en la sección 1.3, flujo del examen en la 2.1, arquitectura "
        "y clases en la 3.1) se incluyen en el cuerpo del documento. Sus archivos fuente se adjuntan en la "
        "carpeta docs/informe-final/diag del código fuente."))

    A(h3("Anexo D. Código fuente"))
    A(P("El código fuente completo se entrega comprimido junto con este informe. A continuación se incluyen "
        "los archivos más representativos."))
    A(codigo(leer("back/app/core/certificado_firma.py"), "D.1 back/app/core/certificado_firma.py — Firma HMAC de certificados"))
    A(codigo(leer("back/app/core/security_headers.py"), "D.2 back/app/core/security_headers.py — Middleware (herencia y sobreescritura)"))
    A(codigo(leer("back/app/models/alumno.py"), "D.3 back/app/models/alumno.py — Clase de dominio Alumno"))
    A(codigo(leer("back/app/services/calificacion.py"), "D.4 back/app/services/calificacion.py — Calificadores (Strategy) y CalculadoraNotas"))
    A(codigo(leer("back/app/services/excepciones.py"), "D.5 back/app/services/excepciones.py — Jerarquía de excepciones del dominio"))
    A(codigo(leer("back/app/core/login_attempts.py"), "D.6 back/app/core/login_attempts.py — Control de intentos de inicio de sesión"))
    return "".join(x)


# ---------------------------------------------------------------- ensamblado

def toc_cache():
    out = []
    for nivel, texto in ESTRUCTURA_TOC:
        estilo = "TOC1" if nivel == 1 else "TOC2"
        out.append(f'<w:p><w:pPr><w:pStyle w:val="{estilo}"/></w:pPr>{run(texto, b=(nivel == 1))}</w:p>')
    return out


def construir():
    tmp = os.path.join(BASE, "_build")
    if os.path.exists(tmp):
        shutil.rmtree(tmp)
    with zipfile.ZipFile(PLANTILLA) as z:
        z.extractall(tmp)

    dpath = os.path.join(tmp, "word", "document.xml")
    with open(dpath, encoding="utf-8") as f:
        doc = f.read()

    body_i = doc.find("<w:body>") + len("<w:body>")
    body = doc[body_i:]
    pars = list(re.finditer(r"<w:p[ >].*?</w:p>", body, re.S))
    def par(i):
        return pars[i]

    # --- carátula: TEMA + datos
    cover = body[:par(22).start()]  # hasta antes del TOCHeading (dentro del sdt)

    def linea_dato(p_xml, etiqueta, valor, pendiente=False):
        ppr = re.search(r"<w:pPr>.*?</w:pPr>", p_xml, re.S).group(0)
        rpr = '<w:rPr><w:bCs/><w:sz w:val="36"/><w:szCs w:val="16"/></w:rPr>'
        rpr_v = ('<w:rPr><w:b/><w:bCs/><w:sz w:val="36"/><w:szCs w:val="16"/>'
                 + ('<w:highlight w:val="yellow"/>' if pendiente else "") + "</w:rPr>")
        return (f"<w:p>{ppr}<w:r>{rpr}<w:t xml:space=\"preserve\">{escape(etiqueta)} </w:t></w:r>"
                f"<w:r>{rpr_v}<w:t xml:space=\"preserve\">{escape(valor)}</w:t></w:r></w:p>")

    datos = [
        (7, "Alumno:", "Jesús Martín Marroquín Torres", False),
        (8, "Código:", "[completar]", True),
        (9, "Ciclo:", "[completar]", True),
        (10, "Profesor:", "[completar]", True),
    ]
    # Reemplazos de atrás hacia adelante para no mover los índices previos;
    # el TEMA se reemplaza al final por texto.
    for idx, et, val, pend in reversed(datos):
        p = par(idx)
        cover = cover[:p.start()] + linea_dato(p.group(0), et, val, pend) + cover[p.end():]
    cover = cover.replace("<w:t>TEMA</w:t>", f"<w:t>{escape(TEMA)}</w:t>", 1)

    # --- índice: TOCHeading (22, 23) + campo TOC con caché
    toc_heading = body[par(22).start():par(24).start()]
    campo_ini = ('<w:p><w:pPr><w:pStyle w:val="TOC1"/></w:pPr>'
                 '<w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
                 '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
                 '<w:r><w:fldChar w:fldCharType="separate"/></w:r></w:p>')
    campo_fin = '<w:p><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'
    cierre_sdt = body[par(30).end():par(31).start()]  # </w:sdtContent></w:sdt>
    assert "</w:sdt>" in cierre_sdt, cierre_sdt
    toc = toc_heading + campo_ini + "".join(toc_cache()) + campo_fin + cierre_sdt

    sect = re.search(r"<w:sectPr.*?</w:sectPr>", body, re.S).group(0)
    nuevo_body = cover + toc + contenido() + sect + "</w:body></w:document>"
    doc = doc[:body_i] + nuevo_body
    # namespaces de dibujo
    if "xmlns:wp=" not in doc[:3000]:
        doc = doc.replace("<w:document ", '<w:document xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" ', 1)
    with open(dpath, "w", encoding="utf-8") as f:
        f.write(doc)

    # --- imágenes
    media = os.path.join(tmp, "word", "media")
    os.makedirs(media, exist_ok=True)
    rels_p = os.path.join(tmp, "word", "_rels", "document.xml.rels")
    with open(rels_p, encoding="utf-8") as f:
        rels = f.read()
    nuevas = ""
    for rid, nombre in IMAGENES:
        destino = f"inf_{nombre}"
        if not os.path.exists(os.path.join(media, destino)):
            shutil.copy(os.path.join(DIAG, nombre), os.path.join(media, destino))
        nuevas += (f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/'
                   f'relationships/image" Target="media/{destino}"/>')
    rels = rels.replace("</Relationships>", nuevas + "</Relationships>")
    with open(rels_p, "w", encoding="utf-8") as f:
        f.write(rels)

    # --- numeración de viñetas
    num_p = os.path.join(tmp, "word", "numbering.xml")
    with open(num_p, encoding="utf-8") as f:
        num = f.read()
    abstract = (f'<w:abstractNum w:abstractNumId="{BULLET_NUM}"><w:multiLevelType w:val="hybridMultilevel"/>'
                f'<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/>'
                f'<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="851" w:hanging="284"/></w:pPr>'
                f'<w:rPr><w:rFonts w:ascii="Symbol" w:hAnsi="Symbol" w:hint="default"/></w:rPr></w:lvl>'
                f'<w:lvl w:ilvl="1"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="o"/>'
                f'<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="1418" w:hanging="284"/></w:pPr>'
                f'<w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New" w:hint="default"/></w:rPr></w:lvl>'
                f'</w:abstractNum>')
    # Symbol font requiere el carácter F0B7; usamos fuente normal con "•" para máxima compatibilidad
    abstract = abstract.replace('<w:rFonts w:ascii="Symbol" w:hAnsi="Symbol" w:hint="default"/>',
                                '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:hint="default"/>')
    i = num.find("<w:num ")
    num = num[:i] + abstract + num[i:]
    nuevo_num = f'<w:num w:numId="{BULLET_NUM}"><w:abstractNumId w:val="{BULLET_NUM}"/></w:num>'
    ancla = "<w:numIdMacAtCleanup" if "<w:numIdMacAtCleanup" in num else "</w:numbering>"
    num = num.replace(ancla, nuevo_num + ancla, 1)
    with open(num_p, "w", encoding="utf-8") as f:
        f.write(num)

    # --- actualizar campos (índice) al abrir
    set_p = os.path.join(tmp, "word", "settings.xml")
    with open(set_p, encoding="utf-8") as f:
        st = f.read()
    if "<w:updateFields" not in st:
        st = st.replace("<w:footnotePr>", '<w:updateFields w:val="true"/><w:footnotePr>', 1)
    with open(set_p, "w", encoding="utf-8") as f:
        f.write(st)

    # --- empaquetar
    if os.path.exists(SALIDA):
        os.remove(SALIDA)
    with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED) as z:
        # [Content_Types].xml primero
        z.write(os.path.join(tmp, "[Content_Types].xml"), "[Content_Types].xml")
        for raiz, _, archivos in os.walk(tmp):
            for a in archivos:
                full = os.path.join(raiz, a)
                arc = os.path.relpath(full, tmp).replace(os.sep, "/")
                if arc == "[Content_Types].xml":
                    continue
                z.write(full, arc)
    shutil.rmtree(tmp)
    print("Generado:", SALIDA, f"({len(IMAGENES)} imágenes, {CONT['fig']} figuras, {CONT['tab']} tablas)")


if __name__ == "__main__":
    construir()
