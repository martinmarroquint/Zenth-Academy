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

# Paleta de la aplicación (Tailwind primary / teal, front/tailwind.config.js)
C_OSCURO = "115E59"    # primary-800: títulos de sección
C_MEDIO = "0F766E"     # primary-700: subtítulos y encabezados de tabla
C_PRIMARIO = "0D9488"  # primary-600: títulos de tercer nivel y etiquetas
C_CLARO = "5EEAD4"     # primary-300: líneas y bordes
C_FONDO = "F0FDFA"     # primary-50: filas alternas y bloques de código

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
           f'<w:b/><w:bCs/><w:color w:val="{C_OSCURO}"/><w:sz w:val="30"/><w:szCs w:val="30"/>')
    borde = f'<w:pBdr><w:bottom w:val="single" w:sz="8" w:space="4" w:color="{C_CLARO}"/></w:pBdr>'
    return (f'<w:p><w:pPr><w:pStyle w:val="Heading1"/><w:pageBreakBefore/>{borde}'
            f'<w:spacing w:before="120" w:after="240"/><w:rPr>{rpr}</w:rPr></w:pPr>'
            f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')


def h2(text):
    rpr = (f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>'
           f'<w:b/><w:bCs/><w:caps w:val="0"/><w:color w:val="{C_MEDIO}"/><w:sz w:val="26"/><w:szCs w:val="26"/>')
    return (f'<w:p><w:pPr><w:pStyle w:val="Heading2"/><w:spacing w:before="240" w:after="120"/>'
            f'<w:ind w:left="284"/><w:rPr>{rpr}</w:rPr></w:pPr>'
            f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')


def h3(text):
    rpr = (f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>'
           f'<w:b/><w:bCs/><w:smallCaps w:val="0"/><w:color w:val="{C_PRIMARIO}"/><w:sz w:val="24"/><w:szCs w:val="24"/>')
    return (f'<w:p><w:pPr><w:pStyle w:val="Heading3"/><w:spacing w:before="200" w:after="80"/>'
            f'<w:ind w:left="567"/><w:rPr>{rpr}</w:rPr></w:pPr>'
            f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')


CONT = {"fig": 0, "tab": 0}
LEYENDAS = {"fig": [], "tab": []}


def caption(kind, text):
    """Título en formato APA, encima del elemento: «Tabla N» en negrita y el título en cursiva.

    Lleva un campo SEQ para que Word pueda armar el índice de figuras y de tablas.
    """
    CONT[kind] += 1
    n = CONT[kind]
    label = "Figura" if kind == "fig" else "Tabla"
    LEYENDAS[kind].append(f"{label} {n}. {text}")
    seq = (f'<w:r><w:rPr><w:b/><w:color w:val="{C_MEDIO}"/></w:rPr><w:t xml:space="preserve">{label} </w:t></w:r>'
           f'<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
           f'<w:r><w:instrText xml:space="preserve"> SEQ {label} \\* ARABIC </w:instrText></w:r>'
           f'<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
           f'<w:r><w:rPr><w:b/><w:noProof/><w:color w:val="{C_MEDIO}"/></w:rPr><w:t>{n}</w:t></w:r>'
           f'<w:r><w:fldChar w:fldCharType="end"/></w:r>')
    seq = seq.replace("<w:rPr><w:b/>", f'<w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/><w:b/>')
    titulo = '<w:r><w:br/></w:r>' + run(text, i=True, sz=24)
    return para(seq + titulo, jc="left", before=200, after=80, line=240, keep=True)


def fuente(text="Elaboración propia."):
    return para(run("Nota. ", i=True, sz=20) + run(text, sz=20), jc="left", before=40, after=200, line=240)


def indice_leyendas():
    """Índice de figuras y de tablas (campos TOC \\c con caché)."""
    out = []
    for kind, titulo, label in (("fig", "ÍNDICE DE FIGURAS", "Figura"), ("tab", "ÍNDICE DE TABLAS", "Tabla")):
        brk = "<w:pageBreakBefore/>" if kind == "fig" else ""
        out.append(f'<w:p><w:pPr>{brk}<w:spacing w:before="240" w:after="240"/><w:jc w:val="center"/></w:pPr>'
                   + run(titulo, b=True, sz=28, color=C_OSCURO) + "</w:p>")
        entradas = LEYENDAS[kind]
        for k, texto in enumerate(entradas):
            pre = ""
            if k == 0:
                pre = ('<w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
                       f'<w:r><w:instrText xml:space="preserve"> TOC \\h \\z \\c "{label}" </w:instrText></w:r>'
                       '<w:r><w:fldChar w:fldCharType="separate"/></w:r>')
            post = '<w:r><w:fldChar w:fldCharType="end"/></w:r>' if k == len(entradas) - 1 else ""
            out.append('<w:p><w:pPr><w:pStyle w:val="TableofFigures"/><w:spacing w:after="60"/></w:pPr>'
                       + pre + run(texto, sz=22) + post + "</w:p>")
    return "".join(out)


def celda(content_xml, w, fill=None, vmerge=None):
    tcpr = f'<w:tcW w:w="{w}" w:type="dxa"/>'
    if fill:
        tcpr += f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>'
    tcpr += '<w:tcMar><w:top w:w="40" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/></w:tcMar>'
    return f"<w:tc><w:tcPr>{tcpr}</w:tcPr>{content_xml}</w:tc>"


def tabla(filas, anchos, header=True, sz=20):
    assert abs(sum(anchos) - ANCHO_TEXTO) < 5, sum(anchos)
    borde = '<w:{0} w:val="single" w:sz="4" w:space="0" w:color="99F6E4"/>'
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
            xml += celda("".join(parrafos), w, fill=C_MEDIO if es_h else (C_FONDO if k % 2 == 0 else None))
        xml += "</w:tr>"
    xml += "</w:tbl>"
    return xml + para("", after=60, line=240)


def codigo(texto, titulo=None):
    lineas = texto.rstrip("\n").split("\n")
    ps = []
    for ln in lineas:
        ps.append(para(run(ln if ln else " ", font="Consolas", sz=16), jc="left", after=0, line=240))
    borde = '<w:{0} w:val="single" w:sz="6" w:space="0" w:color="' + C_CLARO + '"/>'
    bordes = "".join(borde.format(x) for x in ["top", "left", "bottom", "right"])
    xml = (f'<w:tbl><w:tblPr><w:tblW w:w="{ANCHO_TEXTO}" w:type="dxa"/><w:tblBorders>{bordes}</w:tblBorders>'
           f'<w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="80" w:type="dxa"/><w:left w:w="120" w:type="dxa"/>'
           f'<w:bottom w:w="80" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tblCellMar></w:tblPr>'
           f'<w:tblGrid><w:gridCol w:w="{ANCHO_TEXTO}"/></w:tblGrid><w:tr>'
           + celda("".join(ps), ANCHO_TEXTO, fill=C_FONDO) + "</w:tr></w:tbl>")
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
    path = os.path.join(BASE, nombre) if "/" in nombre else os.path.join(DIAG, nombre)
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
    """El texto del informe vive en contenido_informe.py."""
    import sys
    import types
    sys.path.insert(0, BASE)
    import contenido_informe
    h = types.SimpleNamespace(
        P=P, bullet=bullet, h1=h1, h2=h2, h3=h3, tabla=tabla, caption=caption, fuente=fuente,
        imagen=imagen, codigo=codigo, placeholder=placeholder, para=para, run=run, leer=leer)
    return contenido_informe.construir(h)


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
    cuerpo = contenido()  # primero, para conocer las leyendas
    nuevo_body = cover + toc + indice_leyendas() + cuerpo + sect + "</w:body></w:document>"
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
        destino = "inf_" + os.path.basename(nombre)
        if not os.path.exists(os.path.join(media, destino)):
            origen = os.path.join(BASE, nombre) if "/" in nombre else os.path.join(DIAG, nombre)
            shutil.copy(origen, os.path.join(media, destino))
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
