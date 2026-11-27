# -*- coding: utf-8 -*-
"""
contenido_informe.py — Texto del informe final (secciones 1 a 4, bibliografía y anexos).

Lo usa build_informe.py, que aporta las funciones de formato mediante el
objeto `h` (P, h1, h2, h3, tabla, caption, imagen, codigo, ...).
Redacción guiada por el informe de referencia "Proyecto Arena7 - Grupo 4":
tercera persona, tablas codificadas (PS, OE, RF, RNF, RN) y títulos en formato APA.
"""


def construir(h):
    x = []
    A = x.append
    P, bullet, h1, h2, h3 = h.P, h.bullet, h.h1, h.h2, h.h3
    tabla, caption, fuente, imagen = h.tabla, h.caption, h.fuente, h.imagen
    codigo, placeholder, para, run, leer = h.codigo, h.placeholder, h.para, h.run, h.leer

    # =====================================================================
    # 1. ASPECTOS GENERALES
    # =====================================================================
    A(h1("1. ASPECTOS GENERALES"))
    A(h2("1.1 Descripción del problema"))

    A(h3("Presentación del proyecto"))
    A(P("El presente informe documenta el desarrollo de **Zenth Academy**, una plataforma web de gestión del "
        "aprendizaje (LMS, *Learning Management System*) construida como trabajo final del curso de Algoritmos y "
        "Estructura de Datos. El sistema reemplaza la gestión manual de la enseñanza, hoy basada en mensajes de "
        "WhatsApp, hojas de cálculo de Excel y exámenes en papel, por una aplicación centralizada que permite "
        "crear cursos, impartir contenidos, evaluar en línea con calificación automática y emitir certificados "
        "verificables."))
    A(P("El documento reúne el análisis de la problemática, los objetivos y el alcance de la solución, el modelado "
        "del proceso actual y del propuesto (AS IS / TO BE), los requerimientos, el diseño de la aplicación y su "
        "desarrollo: la organización en módulos y clases, la aplicación de la Programación Orientada a Objetos, "
        "las estructuras de control, el manejo de excepciones y las estructuras de datos empleadas."))

    A(h3("Visión del producto"))
    A(P("Zenth Academy se concibe como una plataforma educativa todo en uno que compite con soluciones como "
        "Moodle, Canvas, Google Classroom o Edmodo en la experiencia de uso, sin sacrificar potencia. Su "
        "promesa de valor es ofrecer **un solo lugar** donde el docente crea cursos, imparte contenido, evalúa, "
        "califica, certifica y construye comunidad, y donde el estudiante aprende, practica, rinde "
        "evaluaciones y obtiene certificados verificables. El diseño se rige por seis principios:"))
    A(caption("tab", "Principios rectores del diseño"))
    A(tabla([
        ["N.°", "Principio", "Significado"],
        ["1", "Curso como centro", "El curso es la unidad de trabajo del docente y la unidad de aprendizaje del estudiante."],
        ["2", "Estructura predecible", "Todo curso sigue el mismo esqueleto: Configuración → Contenido → Estudiantes → Solicitudes → Certificados → Foro."],
        ["3", "Bajo acoplamiento, alta cohesión", "Módulos independientes (Cursos, Materiales, Exámenes, Foro…) que se comunican mediante una API."],
        ["4", "Multi-rol y multi-empresa", "Jerarquía administrador → docente → estudiante, con los datos de cada empresa aislados."],
        ["5", "Cero fricción para compartir", "El docente proyecta su material en el aula con un código QR, sin que la pantalla del aula necesite iniciar sesión."],
        ["6", "Datos accionables", "El progreso, las calificaciones y las solicitudes son medibles y exportables."],
    ], [700, 2600, 5631], sz=20))
    A(fuente("Adaptado del documento maestro de arquitectura del proyecto (FLUJO.md)."))

    A(h3("Contexto"))
    A(P("Academias, institutos y docentes independientes dictan cursos presenciales y virtuales a grupos de "
        "estudiantes que deben recibir material, rendir evaluaciones y, al finalizar, obtener una constancia de "
        "aprobación. En la práctica, esta operación se sostiene con herramientas de uso cotidiano que no fueron "
        "diseñadas para la gestión académica: el material se reparte por WhatsApp, correo electrónico o memorias "
        "USB; la lista de alumnos y sus notas se registra en hojas de Excel; los exámenes se imprimen, se aplican "
        "en papel y se corrigen a mano; y los certificados se elaboran en Word sin ningún mecanismo que permita "
        "comprobar su autenticidad."))
    A(P("Este esquema mantiene el servicio en funcionamiento, pero concentra la carga en el docente, dispersa la "
        "información en varios canales y no deja una trazabilidad confiable del avance, las notas ni los "
        "certificados emitidos."))

    A(h3("Problema principal"))
    A(P("La enseñanza y la evaluación se gestionan de forma **manual y descentralizada**: el material, el registro "
        "de alumnos, las calificaciones y los certificados viven en archivos y chats independientes, y todos los "
        "procesos dependen del trabajo manual del docente. Esta situación provoca pérdida de tiempo en la "
        "corrección, errores de cálculo en las notas, ausencia de control en los exámenes y certificados "
        "fáciles de falsificar, lo que perjudica la calidad del servicio educativo y limita su crecimiento."))
    A(P("Formulado como pregunta: **¿de qué manera una aplicación web, desarrollada con Programación Orientada a "
        "Objetos y estructuras de datos adecuadas, puede centralizar y automatizar la gestión de cursos, la "
        "evaluación y la certificación académica, garantizando resultados exactos y sin interrupciones?**"))

    A(h3("Problemas secundarios"))
    A(caption("tab", "Problemas secundarios y sus causas"))
    A(tabla([
        ["Código", "Problema secundario", "Causa raíz", "Consecuencia"],
        ["PS01", "Material disperso", "Se comparte por WhatsApp, correo o USB", "Versiones distintas y archivos perdidos"],
        ["PS02", "Registro de alumnos duplicado", "Listas en Excel sin identificador único", "Errores de digitación y datos inconsistentes"],
        ["PS03", "Corrección lenta y con errores", "Calificación y promedios manuales", "Horas de trabajo y notas mal calculadas"],
        ["PS04", "Exámenes sin control", "Evaluación en papel sin tiempo ni intentos controlados", "Copia, demoras y resultados poco confiables"],
        ["PS05", "Certificados falsificables", "Documentos editables sin firma ni registro", "Pérdida de credibilidad de la institución"],
        ["PS06", "Sin seguimiento del avance", "No existe un registro del progreso por tema", "El alumno no recibe retroalimentación oportuna"],
        ["PS07", "Datos personales expuestos", "Archivos compartidos sin control de acceso", "Riesgo para la privacidad (DNI, correo, notas)"],
    ], [900, 2400, 2900, 2731], sz=20))
    A(fuente())

    A(h3("Impacto en la gestión educativa"))
    A(P("Los problemas descritos afectan tres dimensiones. En lo **operativo**, el docente invierte gran parte de su "
        "tiempo en tareas repetitivas (enviar material, corregir y transcribir notas) en lugar de enseñar. En lo "
        "**académico**, el estudiante no conoce su avance ni recibe retroalimentación inmediata, y las "
        "evaluaciones pierden confiabilidad. En lo **institucional**, la imposibilidad de verificar los "
        "certificados y la exposición de datos personales afectan la reputación y el cumplimiento de la "
        "Ley N.° 29733 de Protección de Datos Personales."))

    A(h3("Justificación de la solución tecnológica"))
    A(P("Una aplicación web centralizada resuelve los problemas desde su causa: un único repositorio de datos "
        "elimina la duplicidad (PS01, PS02); los algoritmos de calificación automática garantizan notas exactas "
        "e inmediatas (PS03); el control de tiempo, intentos y cambios de pestaña aporta confiabilidad a los "
        "exámenes (PS04); la firma criptográfica HMAC-SHA256 hace verificables los certificados (PS05); el "
        "registro del progreso por lección permite el seguimiento (PS06); y la autenticación con roles protege "
        "la información (PS07). Además, el uso de Programación Orientada a Objetos permite organizar el sistema "
        "en módulos independientes, fáciles de mantener y ampliar."))

    A(h2("1.2 Objetivos de la Solución"))
    A(h3("Objetivo general"))
    A(P("Desarrollar una aplicación web multi-rol (administrador, docente y estudiante) que centralice y "
        "automatice la gestión de cursos, la evaluación en línea y la certificación académica, aplicando "
        "Programación Orientada a Objetos, estructuras de datos y manejo de excepciones para garantizar "
        "resultados exactos y una operación sin interrupciones."))
    A(h3("Objetivos específicos"))
    A(caption("tab", "Objetivos específicos y problemas que atienden"))
    A(tabla([
        ["Código", "Objetivo específico", "Atiende"],
        ["OE01", "Permitir al docente crear cursos estructurados en módulos y lecciones (video, texto, material y examen), y proyectar su material en el aula mediante una sala con código QR.", "PS01"],
        ["OE02", "Registrar a los alumnos en un directorio unificado identificado por DNI, con su ficha de cursos, notas y certificados, exportable a CSV.", "PS02"],
        ["OE03", "Calcular automáticamente la calificación de cada examen, con puntaje parcial por pregunta y detalle de aciertos.", "PS03"],
        ["OE04", "Aplicar exámenes en línea con límite de tiempo, número de intentos, barajado de preguntas y detección de cambio de pestaña.", "PS04"],
        ["OE05", "Emitir certificados en PDF con un código único y una firma HMAC-SHA256 validable públicamente.", "PS05"],
        ["OE06", "Registrar el progreso del estudiante por lección y aplicar el desbloqueo secuencial del contenido.", "PS06"],
        ["OE07", "Proteger el acceso con autenticación JWT, roles, bloqueo por intentos fallidos y cabeceras de seguridad, mostrando mensajes claros ante cualquier error.", "PS07"],
    ], [900, 6631, 1400], sz=20))
    A(fuente())

    A(h3("Alcance"))
    A(P("**El sistema incluye:**"))
    for t in [
        "Registro e inicio de sesión con correo y contraseña, Google o llave de acceso (huella, Face ID o Windows Hello).",
        "Gestión de cursos, módulos y lecciones, inscripciones, solicitudes de acceso a cursos de pago y progreso del estudiante.",
        "Creación, aplicación y calificación automática de exámenes con varios tipos de pregunta, incluidos exámenes públicos por enlace.",
        "Directorio de alumnos, grupos, calificaciones y exportación de datos.",
        "Emisión automática o manual, descarga y validación pública de certificados.",
        "Carpeta de materiales del docente y sala «Compartir en clase» con código QR para proyectar el material en el aula.",
        "Foro general y por curso, comentarios por lección y pizarra colaborativa.",
        "Panel de administración: usuarios, solicitudes para ser docente, cupones y estadísticas.",
    ]:
        A(bullet(t))
    A(P("**El sistema no incluye:**"))
    for t in [
        "Pasarela de pago en línea: los cursos de pago muestran instrucciones de pago y el docente confirma la inscripción.",
        "Alojamiento propio de video: las lecciones en video se enlazan desde YouTube.",
        "Videoconferencia propia: las clases en vivo se coordinan mediante integraciones con herramientas externas (Teams, Zoom).",
        "Aplicación móvil nativa: el acceso desde el celular es mediante el navegador (diseño adaptable).",
    ]:
        A(bullet(t))

    A(h3("Usuarios del sistema"))
    A(caption("tab", "Usuarios del sistema y nivel de acceso"))
    A(tabla([
        ["Actor", "Descripción", "Nivel de acceso"],
        ["Administrador", "Responsable de la plataforma: gestiona usuarios, aprueba docentes y supervisa la operación.", "Total"],
        ["Docente", "Crea y dicta cursos, evalúa, califica y emite certificados de sus propios cursos.", "Sus cursos, exámenes y alumnos"],
        ["Estudiante", "Se inscribe en cursos, avanza en las lecciones, rinde exámenes y obtiene certificados.", "Sus inscripciones, notas y certificados"],
        ["Visitante", "Persona sin sesión iniciada: explora el catálogo, valida certificados y responde exámenes publicados por enlace.", "Información pública"],
    ], [1800, 4931, 2200], sz=20))
    A(fuente())

    A(h2("1.3 Gráfico AS IS/TO BE de la problemática"))
    A(P("La figura siguiente contrasta el proceso actual de gestión de la enseñanza (AS IS), con sus deficiencias, "
        "frente al proceso propuesto con la plataforma (TO BE). Cada paso del proceso actual tiene su "
        "equivalente automatizado en el proceso propuesto."))
    A(caption("fig", "Gráfico AS IS / TO BE de la gestión de la enseñanza y evaluación"))
    A(imagen("asis_tobe.png", 15.5))
    A(fuente())
    A(caption("tab", "Comparación entre el proceso actual y el propuesto"))
    A(tabla([
        ["Proceso", "AS IS (proceso actual)", "TO BE (con Zenth Academy)", "Mejora"],
        ["Distribución de material", "WhatsApp, correo, USB", "Material dentro de las lecciones del curso; proyección en el aula con «Compartir en clase»", "Un solo lugar, siempre actualizado"],
        ["Registro de alumnos", "Hojas de Excel duplicadas", "Directorio unificado por DNI", "Datos únicos y exportables"],
        ["Evaluación", "Examen impreso, sin control de tiempo", "Examen en línea con temporizador, intentos y control antitrampa", "Evaluación confiable"],
        ["Calificación", "Manual, con errores de cálculo", "Automática al entregar", "Resultado inmediato y exacto"],
        ["Certificación", "Documento editable sin validación", "PDF con código y firma HMAC", "Verificable en línea"],
        ["Seguimiento", "Al final del curso", "Progreso por lección en tiempo real", "Retroalimentación continua"],
    ], [1700, 2200, 2800, 2231], sz=20))
    A(fuente())

    A(h3("Beneficios esperados y métricas de éxito"))
    A(P("Los beneficios del proceso propuesto se miden con los indicadores que el proyecto definió como "
        "métricas de éxito del producto:"))
    A(caption("tab", "Métricas de éxito del producto"))
    A(tabla([
        ["Beneficio", "Métrica", "Objetivo"],
        ["Agilidad del docente", "Tiempo para crear un curso completo desde cero", "Menos de 5 minutos"],
        ["Cursos bien estructurados", "Cursos con contenido, evaluación y certificado", "Más del 70 %"],
        ["Aprendizaje efectivo", "Estudiantes que completan al menos un curso", "Más del 60 %"],
        ["Clases sin fricción", "Docentes que adoptan «Compartir en clase» con QR", "Más del 80 %"],
        ["Atención oportuna", "Solicitudes de acceso aprobadas en menos de 24 horas", "Más del 90 %"],
        ["Certificación automática", "Certificados emitidos automáticamente", "Más del 50 % de los cursos completados"],
        ["Exactitud de las notas", "Errores de cálculo en la calificación", "Cero (cálculo automático en el servidor)"],
    ], [2400, 4131, 2400], sz=20))
    A(fuente("Métricas tomadas del documento maestro del proyecto (FLUJO.md), sección 12."))

    # =====================================================================
    # 2. DISEÑO DE LA APLICACIÓN
    # =====================================================================
    A(h1("2. DISEÑO DE LA APLICACIÓN"))
    A(h2("2.1 Funcionalidad de la aplicación"))
    A(P("Zenth Academy es una aplicación web cliente-servidor. El usuario interactúa con una interfaz construida "
        "en **React**, que se comunica mediante una API REST con un servidor desarrollado en **Python (FastAPI)**; "
        "la información se almacena en una base de datos **PostgreSQL**. Cada rol accede a un panel propio con "
        "las funciones que le corresponden."))

    A(h3("Módulos y funcionalidades principales"))
    A(caption("tab", "Módulos del sistema"))
    A(tabla([
        ["Módulo", "Funcionalidades", "Rol"],
        ["Autenticación", "Registro, inicio de sesión (correo, Google o llave de acceso), renovación de sesión y cambio de contraseña.", "Todos"],
        ["Cursos", "Catálogo, creación y edición de cursos con módulos y lecciones, desbloqueo secuencial, inscripciones y progreso.", "Docente / Estudiante"],
        ["Exámenes", "Creador con varios tipos de pregunta, temporizador, intentos, barajado, control antitrampa y calificación automática.", "Docente / Estudiante"],
        ["Alumnos", "Directorio unificado, carga masiva, ficha con cursos, exámenes y certificados; exportación CSV.", "Docente / Admin"],
        ["Certificados", "Generación de PDF con plantillas, código único y firma HMAC; validación pública.", "Docente / Estudiante / Visitante"],
        ["Materiales y Compartir en clase", "Carpeta de materiales del docente (enlaces, PDF, presentaciones) y sala con código QR para proyectarlos en la pantalla del aula; historial de sesiones.", "Docente"],
        ["Comunidad", "Foro por curso, comentarios por lección y pizarra colaborativa.", "Docente / Estudiante"],
        ["Administración", "Usuarios, solicitudes de docente, cupones, estadísticas y configuración.", "Admin"],
    ], [1900, 5131, 1900], sz=20))
    A(fuente())

    A(h3("Estructura y ciclo de vida de un curso"))
    A(P("Todo curso sigue el mismo esqueleto, sin importar su tema. El contenido se organiza como un árbol: "
        "el curso contiene módulos y cada módulo contiene lecciones, que a su vez agrupan bloques de contenido."))
    A(codigo(
        "CURSO\n"
        "├── Configuración   título, descripción, imagen, categoría, nivel,\n"
        "│                   precio (gratis / pago), certificado y nota mínima, tipo de bloqueo\n"
        "├── Contenido       Módulo 1 → Lección A (video) · Lección B (texto)\n"
        "│                              Lección C (material) · Lección D (examen)\n"
        "│                   Módulo 2 → ...\n"
        "├── Estudiantes     inscritos, progreso individual, calificaciones, liberar lección\n"
        "├── Solicitudes     acceso a cursos de pago: aprobar / rechazar\n"
        "├── Certificados    emisión automática o manual, código CERT-XXXXXXXX\n"
        "└── Foro            comunidad del curso",
        "Anatomía de un curso"))
    A(P("El curso nace en estado **BORRADOR** (solo lo ve su docente). Al **publicarlo** pasa a **PUBLICADO** y "
        "aparece en el catálogo; los estudiantes se inscriben (o solicitan acceso si es de pago) y avanzan; su "
        "**progreso** sube de 0 a 100 % y, al completarlo, el sistema emite el **certificado** si el promedio "
        "alcanza la nota mínima configurada."))

    A(h3("Flujos de uso por rol"))
    A(P("**Docente: crear y dictar un curso.**"))
    for t in [
        "Obtiene el rol de docente: lo solicita desde su panel con el botón «Ser Docente» y un administrador lo aprueba.",
        "Crea el curso en «Mis Cursos» (queda como borrador) y completa su configuración y su imagen de portada.",
        "Arma el contenido: agrega módulos, lecciones y bloques de video, texto, material o examen.",
        "Crea el examen en «Exámenes» (tiempo, porcentaje de aprobación, intentos, preguntas), lo publica y lo asigna a una lección.",
        "Publica el curso: pasa de BORRADOR a PUBLICADO y aparece en el catálogo.",
        "Dicta: proyecta material con «Compartir en clase», usa la pizarra y responde en el foro.",
        "Da seguimiento en la pestaña «Estudiantes»: progreso, notas, liberación manual de lecciones y exportación CSV.",
        "Atiende las solicitudes de acceso y revisa los certificados emitidos.",
    ]:
        A(bullet(t))
    A(P("**Estudiante: aprender y certificarse.**"))
    for t in [
        "Se registra (nombres, apellidos, correo y contraseña) o entra con Google.",
        "Explora el catálogo con búsqueda y filtros por categoría y nivel.",
        "Se inscribe en un curso gratuito o solicita acceso a uno de pago.",
        "Estudia en orden: cada lección se desbloquea al completar la anterior.",
        "Rinde los exámenes del curso dentro del tiempo y los intentos permitidos.",
        "Consulta su progreso y sus calificaciones en la pestaña «Calificaciones».",
        "Al completar el curso descarga su certificado en PDF, verificable con su código.",
    ]:
        A(bullet(t))
    A(P("**Administrador:** gestiona usuarios y roles, aprueba o rechaza las solicitudes para ser docente, "
        "supervisa cursos y exámenes, revisa estadísticas de acceso y configura la plataforma. **Visitante:** "
        "explora el catálogo, responde exámenes publicados por enlace y valida certificados sin iniciar sesión."))

    A(h3("Reglas de avance en el curso"))
    for t in [
        "Con bloqueo **secuencial** (valor por defecto) la primera lección está abierta y cada una se desbloquea al completar la anterior; las demás muestran un candado.",
        "Para pasar a otro módulo hay que completar **todo** el módulo actual.",
        "Una lección con video se completa cuando el video termina de reproducirse; una lección de texto exige unos segundos mínimos de lectura.",
        "Una lección de examen no se marca a mano: se completa sola al entregar el examen.",
        "El docente puede **liberar manualmente** una lección o cambiar el curso a «Sin bloqueo».",
    ]:
        A(bullet(t))

    A(h3("Configuración de un examen"))
    A(caption("tab", "Parámetros de configuración de un examen"))
    A(tabla([
        ["Parámetro", "Descripción"],
        ["Tiempo límite", "Minutos disponibles; al vencer, el examen se entrega automáticamente."],
        ["Porcentaje de aprobación", "Porcentaje mínimo de puntos para aprobar (por defecto 60 %)."],
        ["Intentos", "1, 2, 3, 5, 10 o ilimitados."],
        ["Fechas", "Inicio y cierre opcionales del periodo para rendirlo."],
        ["Límite de violaciones", "Cuántos cambios de pestaña se toleran y qué ocurre al superarlo."],
        ["Contraseña", "Restringe el examen a quienes la conozcan."],
        ["Acceso público", "Genera un enlace para rendir el examen fuera del curso."],
        ["Modo anónimo", "Oculta el nombre del alumno al calificar."],
        ["Estado", "Borrador (en edición), Publicado (disponible) o Cerrado (solo consulta)."],
    ], [2600, 6331], sz=20))
    A(fuente("Elaborado a partir del manual de uso para docentes del sistema."))

    A(h3("Compartir en clase"))
    A(P("Para las clases presenciales, el docente proyecta su material en la pantalla del aula sin iniciar "
        "sesión en esa computadora, de forma similar a WhatsApp Web:"))
    for t in [
        "El docente prepara su carpeta con el material (enlaces, PDF, presentaciones).",
        "Pulsa «Compartir en clase»: se crea una sala con un código y un QR de vinculación.",
        "La computadora del aula abre la dirección pública de la sala, sin iniciar sesión, y muestra el QR.",
        "El docente escanea el QR con su celular; solo el dueño de la sala puede vincularse.",
        "Desde su celular elige el material, que aparece en la pantalla del aula.",
        "Al terminar cierra la sala; la sesión queda registrada en el historial con su duración.",
    ]:
        A(bullet(t))
    A(P("Por privacidad, el código QR es **exclusivo del docente**: los alumnos no reciben material por QR, sino "
        "desde su perfil, dentro de las lecciones de sus cursos, y la pantalla pública no expone datos del docente."))

    A(h3("Requerimientos funcionales"))
    A(P("Los requerimientos se obtuvieron del análisis de la problemática y de las necesidades de docentes y "
        "estudiantes. Se codifican para facilitar su trazabilidad hacia los módulos del sistema."))
    A(caption("tab", "Requerimientos funcionales"))
    A(tabla([
        ["Código", "Requerimiento", "Módulo", "Prioridad"],
        ["RF01", "Registrar usuarios con nombres, apellidos, correo y contraseña.", "Autenticación", "Alta"],
        ["RF02", "Autenticar con correo y contraseña, Google o llave de acceso, y renovar la sesión con un token de actualización.", "Autenticación", "Alta"],
        ["RF03", "Permitir a un estudiante solicitar el rol de docente y al administrador aprobar o rechazar la solicitud.", "Administración", "Media"],
        ["RF04", "Crear, editar, publicar y eliminar cursos con módulos y lecciones de video, texto, material y examen.", "Cursos", "Alta"],
        ["RF05", "Inscribir estudiantes en cursos y registrar su progreso por lección, con desbloqueo secuencial.", "Cursos", "Alta"],
        ["RF06", "Crear exámenes con opción múltiple, verdadero/falso, relacionar, completar, ordenamiento, respuesta corta, ensayo y encuesta.", "Exámenes", "Alta"],
        ["RF07", "Configurar tiempo límite, número de intentos, puntaje de aprobación y barajado de preguntas.", "Exámenes", "Alta"],
        ["RF08", "Rendir el examen con temporizador, registrar cambios de pestaña y entregar automáticamente al vencer el tiempo.", "Exámenes", "Alta"],
        ["RF09", "Calificar automáticamente el examen y mostrar la nota y el detalle por pregunta.", "Exámenes", "Alta"],
        ["RF10", "Gestionar el directorio de alumnos y grupos, con carga masiva y exportación CSV.", "Alumnos", "Media"],
        ["RF11", "Emitir certificados en PDF con código único y firma HMAC.", "Certificados", "Alta"],
        ["RF12", "Validar públicamente un certificado a partir de su código.", "Certificados", "Alta"],
        ["RF13", "Proyectar el material del docente en la pantalla del aula mediante una sala vinculada por código QR.", "Compartir en clase", "Media"],
        ["RF14", "Publicar mensajes y respuestas en el foro del curso y comentar las lecciones.", "Comunidad", "Baja"],
        ["RF15", "Mostrar al administrador estadísticas de usuarios, cursos y actividad.", "Administración", "Media"],
        ["RF16", "Consultar el historial de exámenes, notas y certificados del estudiante.", "Cursos / Exámenes", "Media"],
        ["RF17", "Solicitar acceso a un curso de pago y permitir al docente aprobar o rechazar la solicitud.", "Cursos", "Alta"],
        ["RF18", "Permitir al docente registrar notas manuales y liberar lecciones a un estudiante.", "Cursos", "Media"],
        ["RF19", "Publicar un examen por enlace público, opcionalmente protegido con contraseña.", "Exámenes", "Media"],
        ["RF20", "Emitir automáticamente el certificado al completar el curso con la nota mínima requerida.", "Certificados", "Alta"],
    ], [900, 5131, 1700, 1200], sz=19))
    A(fuente())

    A(h3("Requerimientos no funcionales"))
    A(caption("tab", "Requerimientos no funcionales"))
    A(tabla([
        ["Código", "Categoría", "Descripción"],
        ["RNF01", "Seguridad", "Contraseñas almacenadas con hash; sesión mediante JWT con token de acceso y de actualización."],
        ["RNF02", "Seguridad", "Bloqueo temporal tras 5 intentos fallidos de inicio de sesión (15 minutos) y límite de peticiones por IP."],
        ["RNF03", "Seguridad", "Cabeceras de seguridad (CSP, X-Frame-Options, HSTS) y control de acceso por rol en cada operación."],
        ["RNF04", "Confiabilidad", "Ningún error debe interrumpir la aplicación: las excepciones se capturan y se informan con un mensaje claro."],
        ["RNF05", "Exactitud", "La calificación se calcula en el servidor; la nota enviada por el navegador no se toma como válida."],
        ["RNF06", "Usabilidad", "Interfaz adaptable a computadora, tableta y celular; mensajes de validación junto a cada campo."],
        ["RNF07", "Mantenibilidad", "Código organizado en paquetes por responsabilidad, documentado y con pruebas automáticas."],
        ["RNF08", "Portabilidad", "Funciona con PostgreSQL en producción y SQLite en pruebas, sin cambios en el código."],
    ], [1000, 1700, 6231], sz=20))
    A(fuente())

    A(h3("Reglas de negocio"))
    A(caption("tab", "Reglas de negocio"))
    A(tabla([
        ["Código", "Regla"],
        ["RN01", "Solo un administrador puede otorgar el rol de docente, previa solicitud del usuario."],
        ["RN02", "Un estudiante solo puede rendir los exámenes de los cursos en los que está inscrito y que estén publicados."],
        ["RN03", "Un examen no puede rendirse más veces que los intentos permitidos (por defecto, 1)."],
        ["RN04", "Si el tiempo límite vence, el examen se entrega automáticamente con las respuestas registradas."],
        ["RN05", "La calificación es el porcentaje de puntos obtenidos sobre los puntos calificables; las preguntas de ensayo y de encuesta no suman al total."],
        ["RN06", "Los intentos marcados como trampa no se consideran; para la lección se conserva la mejor nota válida."],
        ["RN07", "Con desbloqueo secuencial, una lección se habilita solo al completar la anterior."],
        ["RN08", "Un certificado es válido solo si su firma HMAC coincide con los datos registrados."],
        ["RN09", "Cada docente ve únicamente a sus propios alumnos y la información de su empresa (aislamiento por empresa)."],
        ["RN10", "Un curso en BORRADOR no es visible para los estudiantes; solo los cursos PUBLICADOS aparecen en el catálogo."],
        ["RN11", "En un curso de pago, el estudiante accede al contenido solo cuando el docente aprueba su solicitud."],
        ["RN12", "El certificado se emite automáticamente al completar el 100 % del curso si el promedio de notas alcanza la nota mínima; no se duplica."],
        ["RN13", "El código QR de «Compartir en clase» es exclusivo del docente: solo el dueño de la sala puede vincularse, enviar material o cerrarla."],
    ], [1000, 7931], sz=20))
    A(fuente())

    A(h3("Proceso principal: rendir y calificar un examen"))
    A(P("La figura siguiente muestra el flujo del proceso más representativo del sistema. En él se observan las "
        "estructuras **condicionales** (validaciones de acceso, intentos y tiempo), **repetitivas** (recorrido de "
        "cada pregunta) y el **manejo de excepciones** durante el cálculo de la nota."))
    A(caption("fig", "Diagrama de flujo del proceso de rendir y calificar un examen"))
    A(imagen("flujo_examen.png", 11.5))
    A(fuente())
    A(P("La calificación se obtiene con la fórmula:"))
    A(para(run("calificación (%) = (puntos obtenidos ÷ puntos totales) × 100", b=True, sz=24), jc="center", after=160))
    A(P("En las preguntas de verdadero/falso, relacionar, completar y ordenamiento se otorga **puntaje parcial** "
        "proporcional a los aciertos. Por ejemplo, si un examen tiene 10 puntos posibles y el alumno obtiene "
        "7,5 puntos, su calificación es 7,5 ÷ 10 × 100 = **75 %**; con un puntaje de aprobación de 60 %, el "
        "examen se considera aprobado. La nota del examen pasa a la lección conservando el **mejor intento "
        "válido** (se descartan los marcados como trampa). Las notas que el docente registra manualmente usan "
        "la escala vigesimal (0 a 20), igual que la nota mínima del certificado."))

    A(h3("Validaciones y mensajes al usuario"))
    A(caption("tab", "Validaciones principales y mensajes mostrados"))
    A(tabla([
        ["Situación", "Validación", "Mensaje / comportamiento"],
        ["Inicio de sesión fallido", "Credenciales incorrectas; 5 intentos fallidos bloquean 15 minutos", "\"Credenciales incorrectas\" / aviso de bloqueo temporal (HTTP 429)"],
        ["Registro", "Correo válido y único, contraseña de 6 caracteres como mínimo", "Indica el campo con error antes de enviar"],
        ["Acceso a examen", "Inscripción en el curso y examen publicado", "Acceso denegado con el motivo (HTTP 403)"],
        ["Intentos agotados", "Intentos usados ≥ intentos permitidos", "\"Límite de intentos alcanzado\""],
        ["Tiempo agotado", "Hora actual posterior al vencimiento", "Entrega automática; \"El plazo para entregar el examen ha expirado\""],
        ["Cambio de pestaña", "Evento de visibilidad del navegador", "Ventana de advertencia; se registra la violación"],
        ["Archivo subido", "Extensión permitida y tamaño ≤ 5 MB", "Mensaje con el motivo del rechazo"],
        ["Recurso inexistente", "Examen o grupo no encontrado", "\"Examen no encontrado\" / \"Grupo no encontrado\" (HTTP 404)"],
        ["Certificado inválido", "Firma HMAC no coincide o código inexistente", "Se informa que el certificado no es válido"],
        ["Error interno", "Cualquier excepción no prevista", "Mensaje genérico al usuario; el detalle queda en el registro del servidor"],
    ], [2100, 3300, 3531], sz=19))
    A(fuente())

    A(h2("2.2 Pantalla (imágenes) de la solución"))
    A(P("La tabla siguiente presenta las pantallas principales de la aplicación y, a continuación, su captura "
        "en ejecución con una descripción de lo que muestra."))
    # (código, pantalla, ruta, rol, captura, descripción)
    pantallas = [
        ("P01", "Inicio de sesión", "/", "Visitante", "P01_inicio",
         "Tarjeta «Iniciar sesión» con correo y contraseña, ingreso con Google o con huella / Face ID (llave de "
         "acceso) y enlace «Regístrate». A la izquierda, el QR de «Compartir en clase» para vincular la pantalla "
         "del aula sin escribir contraseña. Al pie, los enlaces a los tres manuales."),
        ("P02", "Registro", "/registro", "Visitante", "P02_registro",
         "Formulario «Crear cuenta»: nombres, apellidos, correo, contraseña (mínimo 6 caracteres), teléfono e "
         "institución opcionales, con el enlace para solicitar acceso como docente."),
        ("P03", "Panel del docente", "/docente", "Docente", "P03_panel_docente",
         "Menú lateral por secciones (Panel, Cursos, Materiales, Herramientas, Comunidad, Configuración) y "
         "dashboard con indicadores: cursos, estudiantes, solicitudes y certificados emitidos; estudiantes por "
         "curso, estado de exámenes y progreso promedio."),
        ("P04", "Gestión del curso", "/docente/cursos", "Docente", "P04_gestion_curso",
         "Ficha del curso con sus datos y estado (PUBLICADO), y las pestañas Contenido, Foro, Estudiantes, "
         "Solicitudes, Certificados y Configuración; el contenido se organiza en módulos y lecciones numeradas."),
        ("P05", "Seguimiento de estudiantes", "pestaña Estudiantes", "Docente", "P04b_estudiantes_curso",
         "Totales de inscritos, completados, en progreso y promedio; filtros por estado, ordenamiento, buscador y "
         "botón «Exportar CSV». Cada alumno muestra su porcentaje de avance y sus lecciones completadas."),
        ("P06", "Preguntas de un examen", "/docente/examenes", "Docente", "P05_preguntas_examen",
         "Vista de las preguntas de un examen publicado: tiempo límite, porcentaje de aprobación, tipo y puntaje de "
         "cada pregunta, con sus alternativas."),
        ("P07", "Mis cursos y catálogo", "/estudiante/cursos", "Estudiante", "P06_mis_cursos",
         "Saludo y tarjetas Inscritos, En curso, Completados y Certificados; arriba los cursos inscritos con su "
         "barra de progreso y abajo el «Catálogo de Cursos» con búsqueda y filtros."),
        ("P08", "Curso del estudiante", "/estudiante/cursos/:id", "Estudiante", "P07_curso_estudiante",
         "Ficha del curso con el aviso de acceso completo, la barra de progreso (100 %), la tarjeta «Curso "
         "completado» con el código del certificado y el contenido por módulos con cada lección completada."),
        ("P09", "Lección de examen", "lección de tipo examen", "Estudiante", "P08a_leccion_examen",
         "Tarjeta del examen con tiempo (15 min), número de preguntas, mínimo de aprobación (60 %) e intentos "
         "disponibles; botón «Comenzar examen» y comentarios de la lección."),
        ("P10", "Examen en curso", "lección de tipo examen", "Estudiante", "P08_examen_en_curso",
         "Pregunta actual con sus alternativas, temporizador con el tiempo restante y panel de navegación con las "
         "preguntas respondidas, marcadas y sin responder; botón «Finalizar Examen»."),
        ("P11", "Calificaciones", "pestaña Calificaciones", "Estudiante", "P09_calificaciones",
         "Resumen con actividades con nota, promedio general, evaluaciones aprobadas y progreso; debajo, la nota "
         "de cada evaluación con su módulo, intentos y estado «Aprobado»."),
        ("P12", "Certificado", "/estudiante/certificados", "Estudiante", "P10_certificado",
         "Certificado de finalización con el nombre de la alumna, el curso, la fecha y un código QR de "
         "verificación; acciones Descargar (PDF), Imprimir, Compartir y Verificar en línea."),
        ("P13", "Validación de certificado", "/validar/:codigo", "Visitante", "P11_validar_certificado",
         "Resultado «Certificado Válido» con estudiante, curso, docente, fecha de emisión, estado y la marca "
         "«Firmado digitalmente», sin necesidad de iniciar sesión."),
        ("P14", "Compartir en clase", "/compartir/:codigo", "Docente", "P12_compartir_en_clase",
         "Pantalla del aula con el QR de vinculación, el código de la sala y su tiempo de validez; queda "
         "«Esperando vinculación» hasta que el docente escanea el QR con su celular."),
        ("P15", "Panel del administrador", "/admin", "Administrador", "P13a_panel_admin",
         "Panel de Administración con pestañas Resumen, Usuarios, Cursos, Pagos, Cupones y Configuración, e "
         "indicadores globales de usuarios, cursos, exámenes, promedios y certificados."),
        ("P16", "Solicitudes de docente", "/admin/solicitudes-docente", "Administrador", "P13_solicitudes_docente",
         "Bandeja de postulaciones filtrable por estado (Pendientes, En revisión, Aprobados, Rechazados); cada "
         "solicitud muestra el nombre, la especialidad, la fecha y el acceso al detalle."),
    ]
    A(P("Las capturas se tomaron del sistema en ejecución, con datos de demostración: un docente con el curso "
        "«Inteligencia Artificial» (10 módulos, 40 lecciones y 10 exámenes), una alumna que completó el curso y "
        "obtuvo su certificado, y un postulante a docente."))
    A(caption("tab", "Pantallas del sistema"))
    A(tabla([["Código", "Pantalla", "Ruta", "Rol"]] + [[p[0], p[1], p[2], p[3]] for p in pantallas],
            [900, 3200, 3031, 1800], sz=20))
    A(fuente("Las rutas corresponden al enrutador del frontend (App.jsx)."))
    for cod, nombre, _, _, archivo, desc in pantallas:
        A(caption("fig", f"{cod} – {nombre}"))
        A(imagen(f"capturas/{archivo}.png", 15.5))
        A(P(desc))

    # =====================================================================
    # 3. DESARROLLO DE LA APLICACIÓN
    # =====================================================================
    A(h1("3. DESARROLLO DE LA APLICACIÓN"))
    A(h2("3.1 Estructura general de la aplicación (módulos y clases)"))

    A(h3("Proceso de construcción"))
    A(P("El sistema se construyó de forma incremental entre agosto y noviembre de 2026, con control de versiones "
        "en Git (87 confirmaciones registradas en GitHub). La tabla siguiente resume el paso a paso."))
    A(caption("tab", "Fases de construcción de la aplicación"))
    A(tabla([
        ["Fase", "Actividades", "Resultado"],
        ["1. Análisis y diseño", "Visión, principios, roles, mapa de navegación, modelo de datos y roadmap en el documento maestro de arquitectura (FLUJO.md).", "Arquitectura y plan de trabajo aprobados"],
        ["2. Base del sistema", "Backend con FastAPI y SQLAlchemy, modelo de datos, autenticación JWT y guardas por rol; frontend con React, Vite y Tailwind.", "Proyecto ejecutable con inicio de sesión"],
        ["3. Fase 1 – Cursos (núcleo)", "Cursos con módulos y lecciones en JSON, inscripciones, progreso, desbloqueo secuencial, pestaña Estudiantes, calificaciones, foro por curso, certificados automáticos y exportación CSV.", "Núcleo del LMS funcional"],
        ["4. Exámenes", "Creador con varios tipos de pregunta, temporizador, intentos, barajado, control antitrampa, examen público y calificación automática.", "Evaluación en línea"],
        ["5. Fase 2 – Compartir en clase", "Sala con QR de vinculación, pantalla pública del aula, envío y cierre de material, historial de sesiones y menú «Mi carpeta».", "Proyección de material en el aula"],
        ["6. Fase 3 – Configuración", "Perfil, foto, cambio de contraseña, llaves de acceso y preferencias de la cuenta.", "Cuenta personalizable"],
        ["7. Seguridad", "Bloqueo por intentos fallidos, límite de peticiones, cabeceras de seguridad, firma HMAC de certificados, inicio de sesión con Google y llaves de acceso (huella, Windows Hello).", "Plataforma protegida"],
        ["8. Fase 4 – Calidad y POO", "Corrección de deuda técnica, pruebas automáticas, integración continua, capa de servicios con clases (patrón Strategy) y excepciones propias.", "521 pruebas del backend aprobadas"],
        ["9. Despliegue y documentación", "Publicación del backend (Render) y del frontend (Firebase Hosting); manual técnico, manual de docentes y manual de alumnos dentro de la aplicación.", "Sistema en línea y documentado"],
    ], [2000, 4731, 2200], sz=19))
    A(fuente())

    A(h3("Arquitectura"))
    A(P("La aplicación sigue una **arquitectura en capas**: presentación (frontend), lógica de negocio (backend) "
        "y datos. Cada capa tiene una responsabilidad única y se comunica solo con la capa vecina, lo que "
        "facilita el mantenimiento y las pruebas."))
    A(caption("fig", "Arquitectura en capas de Zenth Academy"))
    A(imagen("arquitectura.png", 15.5))
    A(fuente())
    A(caption("tab", "Pila tecnológica de la solución"))
    A(tabla([
        ["Capa", "Tecnología", "Responsabilidad"],
        ["Presentación", "React 19, Vite, Tailwind CSS, React Router 7", "Interfaz por rol, formularios y validaciones de cliente"],
        ["Negocio", "Python 3.11+, FastAPI, Pydantic", "API REST /api/v1, reglas de negocio y seguridad"],
        ["Persistencia", "SQLAlchemy 2.x (ORM)", "Mapeo objeto-relacional de las entidades"],
        ["Datos", "PostgreSQL (Supabase) / SQLite en pruebas", "Almacenamiento; JSON para estructuras flexibles"],
        ["Calidad", "pytest, Vitest, ESLint, GitHub Actions", "Pruebas automáticas e integración continua"],
    ], [1800, 3400, 3731], sz=20))
    A(fuente())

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
        "│   │   ├── services/        Lógica de negocio: calificación y excepciones\n"
        "│   │   ├── api/             Controladores REST por módulo\n"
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
        "└── docs/                    Manuales e informe",
        "Estructura de carpetas del proyecto"))
    A(caption("tab", "Paquetes principales y su contenido"))
    A(tabla([
        ["Paquete", "Contenido", "Ejemplos"],
        ["services/", "Lógica de negocio reutilizable con clases propias", "CalificadorPregunta y subclases, CalculadoraNotas, ZenthError y subclases"],
        ["models/", "23 clases de dominio mapeadas a tablas", "Usuario, Curso, Examen, Pregunta, ResultadoExamen, Certificado, Alumno"],
        ["schemas/", "Clases Pydantic que validan los datos de entrada y salida", "AlumnoCreate, LoginRequest, TokenResponse"],
        ["api/", "21 controladores (routers) agrupados por módulo", "auth.py, cursos.py, examenes.py, certificados.py"],
        ["core/", "Servicios transversales de seguridad", "security.py, dependencies.py, certificado_firma.py, login_attempts.py"],
        ["front/src/services/", "Un cliente por módulo de la API", "cursosService, examenesService, authService"],
        ["front/src/components/", "Componentes reutilizables por módulo", "CreadorExamen, ExamenActivo, Temporizador, GenerarCertificado"],
    ], [2100, 3300, 3531], sz=19))
    A(fuente())

    A(h3("API REST"))
    A(P("El backend expone **210 operaciones** según su especificación OpenAPI, agrupadas en controladores por módulo "
        "bajo el prefijo `/api/v1`. Todas las respuestas usan JSON y las operaciones protegidas exigen el encabezado "
        "`Authorization: Bearer <token>`. La documentación interactiva se genera automáticamente en `/docs`."))
    A(caption("tab", "Controladores de la API y número de endpoints"))
    A(tabla([
        ["Controlador", "Endpoints", "Contenido principal"],
        ["/auth", "14", "Inicio de sesión, registro, Google, renovación y cierre de sesión, perfil, usuarios"],
        ["/cursos", "37", "Catálogo, CRUD, publicación, inscripción, progreso, bloqueo, calificaciones, solicitudes"],
        ["/examenes", "44", "CRUD, intentos, resultados, revisión, grupos, examen público y sincronizado"],
        ["/alumnos", "11", "Directorio, búsqueda, carga masiva, por grupo o curso"],
        ["/certificados", "6", "Emitir, listar y validar públicamente"],
        ["/foro", "7", "Hilos, respuestas y «me gusta» por curso"],
        ["/pizarra", "9", "Pizarras, sesiones y trazos en vivo"],
        ["/compartir · /historial", "9 · 4", "Salas «Compartir en clase» e historial de sesiones"],
        ["/materiales · /carpeta-docente", "6 · 4", "Materiales y carpeta personal del docente"],
        ["/solicitudes-docente", "9", "Postulación a docente y aprobación del administrador"],
        ["/biblioteca · /webauthn · /cupones", "14 · 7 · 6", "Biblioteca de recursos, llaves de acceso y cupones"],
        ["Otros", "—", "Integraciones, estadísticas de acceso, configuración pública, medios y salud del servicio"],
    ], [2600, 1200, 5131], sz=20))
    A(fuente("Conteo obtenido de la especificación OpenAPI del backend (/api/v1/openapi.json)."))

    A(h3("Seguridad"))
    A(caption("tab", "Medidas de seguridad implementadas"))
    A(tabla([
        ["Medida", "Detalle"],
        ["Contraseñas", "Se guardan como hash (bcrypt/argon2), nunca en texto plano."],
        ["Sesión", "Token JWT de acceso de corta vida y token de actualización con rotación."],
        ["Roles", "Guardas en cada endpoint (administrador, docente, estudiante); devuelven 403 si el rol no corresponde."],
        ["Fuerza bruta", "5 intentos fallidos bloquean el inicio de sesión durante 15 minutos."],
        ["Límite de peticiones", "Límite por IP en las rutas sensibles (inicio de sesión, alta del administrador)."],
        ["Cabeceras", "CSP, X-Frame-Options, HSTS y otras cabeceras en cada respuesta."],
        ["Certificados", "Código firmado con HMAC: no se puede falsificar sin la clave del servidor."],
        ["Archivos", "Validación de extensión permitida y tamaño máximo (5 MB)."],
        ["Multiempresa", "Las tablas principales llevan empresa_id y las consultas filtran por él."],
    ], [2200, 6731], sz=20))
    A(fuente("Elaborado a partir del manual técnico del sistema."))

    A(h3("Particularidades técnicas"))
    for t in [
        "**Módulos como JSON:** no existe una tabla de módulos; la estructura módulos → lecciones se guarda como JSON dentro del curso, porque siempre se lee completa.",
        "**Estados en mayúsculas:** cursos y exámenes usan BORRADOR y PUBLICADO; un estado en minúsculas haría que el curso no aparezca en el catálogo.",
        "**Caché del catálogo:** la lista de cursos se guarda en memoria 60 segundos por usuario y se invalida al publicar o editar.",
        "**Esquema sin herramienta de migraciones:** los cambios de esquema se aplican al arrancar (de forma idempotente) y en el script supabase/schema_completo.sql.",
        "**Pruebas aisladas:** las pruebas usan SQLite en memoria, por lo que no dependen de la base de datos real.",
    ]:
        A(bullet(t))

    A(h3("Diagrama de clases"))
    A(P("La figura siguiente resume las clases principales, sus atributos, métodos y relaciones de herencia y "
        "composición, agrupadas por paquete."))
    A(caption("fig", "Diagrama de clases principales"))
    A(imagen("clases.png", 16))
    A(fuente())

    A(h3("Aplicación de la Programación Orientada a Objetos"))
    A(P("La lógica central de calificación y el manejo de errores del dominio se implementaron en el paquete "
        "`app/services/` aplicando los pilares de la POO. La tabla siguiente resume dónde se aplica cada concepto."))
    A(caption("tab", "Conceptos de POO aplicados en el proyecto"))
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
    A(fuente())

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
    A(caption("tab", "Estructuras de datos y algoritmos aplicados"))
    A(tabla([
        ["Estructura / algoritmo", "Uso en la aplicación"],
        ["Listas (arreglos dinámicos)", "Preguntas de un examen, lecciones de un módulo, resultados registrados en CalculadoraNotas."],
        ["Diccionarios (tablas hash)", "Respuestas del alumno indexadas por número de pregunta y registro tipo → calificador en FabricaCalificadores; acceso en tiempo O(1)."],
        ["Árbol jerárquico (JSON)", "Curso → módulos → lecciones → bloques; se recorre para calcular el progreso y aplicar el desbloqueo secuencial."],
        ["Recorrido secuencial", "El bucle de calificar_examen() visita cada pregunta una sola vez: complejidad O(n)."],
        ["Búsqueda del máximo", "Se obtiene la mejor nota entre los intentos válidos con max(); CalculadoraNotas define __lt__ para poder compararse."],
        ["Filtrado", "Se descartan los intentos marcados como TRAMPA antes de calcular la nota de la lección."],
        ["Barajado y des-barajado", "Las preguntas y columnas se muestran en orden aleatorio y se reordenan con un mapa de índices al calificar."],
        ["Hash criptográfico (HMAC-SHA256)", "Firma de certificados; la verificación compara la firma en tiempo constante."],
        ["Contador con ventana de tiempo", "Registro de intentos fallidos de inicio de sesión para bloquear ataques de fuerza bruta."],
    ], [2900, 6031], sz=20))
    A(fuente())

    A(h3("Nomenclatura y documentación"))
    A(P("Se emplea una nomenclatura uniforme en español: **PascalCase** para las clases (`ResultadoExamen`, "
        "`CalculadoraNotas`), **snake_case** para funciones y variables en Python (`calificar_examen`, "
        "`total_puntos`), **camelCase** en JavaScript (`obtenerCursos`) y MAYÚSCULAS para constantes y estados "
        "(`PUBLICADO`, `EN_CURSO`). Los miembros privados llevan el prefijo `__` y los de uso interno `_`. El "
        "código está documentado con *docstrings* que explican el propósito, los parámetros y las excepciones de "
        "cada clase y función, y con comentarios en los puntos críticos. El sistema cuenta además con tres "
        "manuales: técnico, para docentes y para alumnos."))

    A(h3("Pruebas y calidad"))
    A(caption("tab", "Pruebas automáticas del sistema"))
    A(tabla([
        ["Suite", "Herramienta", "Cantidad", "Qué verifica"],
        ["Backend", "pytest", "521", "API, seguridad, permisos, flujos completos (end-to-end) y cálculo de notas"],
        ["Clases de POO", "pytest", "22 (incluidas en las 521)", "Excepciones, calificadores, encapsulamiento y sobrecarga de CalculadoraNotas"],
        ["Frontend", "Vitest + Testing Library", "84", "Servicios de la API y lógica de componentes"],
        ["Integración continua", "GitHub Actions", "En cada cambio", "Ejecuta las pruebas, el análisis de estilo (ESLint) y la compilación"],
    ], [1800, 2000, 1600, 3531], sz=20))
    A(fuente())

    A(h2("3.2 Formularios del programa"))
    A(P("Los formularios son las pantallas donde el usuario ingresa datos. Cada uno valida la información en el "
        "navegador antes de enviarla y el servidor la vuelve a validar con los esquemas Pydantic; si algún dato "
        "es incorrecto, se muestra un mensaje que indica cómo corregirlo."))
    A(caption("tab", "Formularios del programa"))
    A(tabla([
        ["Formulario", "Componente", "Datos que solicita", "Validaciones"],
        ["Inicio de sesión", "Home.jsx", "Correo, contraseña (o Google / llave de acceso)", "Campos obligatorios; bloqueo tras 5 intentos"],
        ["Registro", "Registro.jsx", "Nombres, apellidos, correo, contraseña", "Correo único y válido; contraseña ≥ 6 caracteres"],
        ["Solicitud de docente", "ModalSolicitudDocente.jsx", "Especialidad, institución, años y detalle de experiencia, motivación, portafolio", "Especialidad obligatoria; queda pendiente hasta que el administrador la revise"],
        ["Crear / editar curso", "CreadorCurso.jsx", "Título, descripción, categoría, nivel, precio, imagen, módulos y lecciones", "Título obligatorio; precio ≥ 0; imagen con formato y tamaño permitidos"],
        ["Contenido de lección", "EditorTexto.jsx", "Texto enriquecido, URL de video, archivos", "URL de YouTube válida; archivos ≤ 5 MB"],
        ["Crear examen", "CreadorExamen.jsx", "Título, tiempo límite, intentos, puntaje de aprobación, preguntas y respuestas", "Al menos una pregunta; puntos ≥ 0; respuesta correcta definida"],
        ["Rendir examen", "ExamenActivo.jsx", "Respuestas a cada pregunta", "Temporizador; confirmación antes de entregar; preguntas sin responder resaltadas"],
        ["Registro de alumnos", "CargarAlumnos.jsx", "Nombres, apellidos, DNI, correo, grado (manual o archivo)", "DNI único; formato de archivo válido"],
        ["Generar certificado", "GenerarCertificado.jsx", "Alumno, curso, plantilla", "Nota mínima del curso alcanzada"],
        ["Validar certificado", "ValidarCertificado.jsx", "Código del certificado", "Código existente y firma HMAC correcta"],
        ["Configuración / perfil", "ConfiguracionPage.jsx", "Datos personales, foto, contraseña, llaves de acceso", "Contraseña actual correcta; nueva contraseña ≥ 6 caracteres"],
    ], [1700, 2000, 2700, 2531], sz=18))
    A(fuente())

    # =====================================================================
    # 4. CONCLUSIONES Y RECOMENDACIONES
    # =====================================================================
    A(h1("4. CONCLUSIONES Y RECOMENDACIONES"))
    A(h3("Conclusiones"))
    for t in [
        "Se cumplió el objetivo general: se desarrolló una plataforma web que centraliza la gestión de cursos, evaluaciones y certificados, reemplazando un proceso disperso en WhatsApp, Excel y papel por un flujo único, trazable y accesible desde cualquier dispositivo.",
        "La Programación Orientada a Objetos permitió organizar más de 200 clases en paquetes con responsabilidades claras. El patrón Strategy (una clase abstracta y una subclase por tipo de pregunta) hace que agregar un tipo de pregunta solo requiera crear una clase, sin modificar el código existente.",
        "Las estructuras de control y el manejo de excepciones en la calificación garantizan resultados exactos (OE03): cada pregunta se evalúa de forma independiente y un dato inválido no interrumpe el examen ni produce notas erróneas. Las excepciones propias del dominio comunican cada error al usuario con un mensaje claro.",
        "El uso de estructuras de datos adecuadas (diccionarios con acceso en tiempo constante, listas y árboles JSON para la jerarquía del curso) y de algoritmos de recorrido, búsqueda y filtrado hizo eficiente el cálculo del progreso y de la mejor nota.",
        "La firma HMAC-SHA256 resolvió la falsificación de certificados (OE05): cualquier persona puede verificar en línea que un certificado es auténtico y no fue alterado.",
        "Las pruebas automáticas (521 en el backend y 84 en el frontend) y la integración continua permitieron detectar y corregir errores antes de publicar, asegurando que la aplicación funcione sin interrupciones.",
    ]:
        A(bullet(t))

    A(h3("Recomendaciones"))
    A(P("**Mejoras futuras**"))
    for t in [
        "Continuar migrando a la capa de servicios la lógica que aún reside en los controladores (inscripciones, progreso del curso, emisión de certificados), siguiendo el modelo aplicado en la calificación.",
        "Extender la jerarquía de excepciones propias al resto de módulos (cursos, alumnos, certificados) para unificar los mensajes de error.",
        "Unificar la escala de notas: hoy la nota del examen se expresa en porcentaje y las notas manuales y la nota mínima del certificado en escala de 0 a 20; convertir el porcentaje a la escala vigesimal evitaría promedios mezclados.",
        "Unificar el doble registro de alumnos (directorio unificado y registro heredado de exámenes) y versionar el esquema con una herramienta de migraciones como Alembic.",
        "Integrar una pasarela de pago en línea para la inscripción a cursos de pago.",
    ]:
        A(bullet(t))
    A(P("**Posibles ampliaciones del sistema**"))
    for t in [
        "Aplicación móvil que consuma la misma API.",
        "Panel de notificaciones (solicitudes, cursos publicados, certificados emitidos) con avisos en tiempo real (WebSocket) y recordatorios por correo.",
        "Valoración de cursos por los estudiantes (calificación con estrellas).",
        "Banco de preguntas reutilizable entre exámenes y generación de reportes estadísticos por curso.",
    ]:
        A(bullet(t))
    A(P("**Recomendaciones para la implementación**"))
    for t in [
        "Realizar una marcha blanca con un curso piloto antes de migrar todos los cursos.",
        "Capacitar a los docentes con el manual incluido en el sistema y recoger su retroalimentación.",
        "Contratar un plan de base de datos con copias de seguridad automáticas antes de usar la plataforma con instituciones reales.",
        "Revisar el cumplimiento de la Ley N.° 29733 (consentimiento y finalidad del tratamiento de datos personales) antes de registrar alumnos reales.",
    ]:
        A(bullet(t))

    # =====================================================================
    # BIBLIOGRAFÍA
    # =====================================================================
    A(h1("BIBLIOGRAFÍAS"))
    refs = [
        "Congreso de la República del Perú. (2011). Ley N.° 29733, Ley de Protección de Datos Personales. Diario Oficial El Peruano.",
        "Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to algorithms (4.ª ed.). MIT Press.",
        "Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). Design patterns: Elements of reusable object-oriented software. Addison-Wesley.",
        "Jones, M., Bradley, J., & Sakimura, N. (2015). JSON Web Token (JWT) (RFC 7519). IETF. https://www.rfc-editor.org/rfc/rfc7519",
        "Joyanes Aguilar, L. (2020). Fundamentos de programación: algoritmos, estructura de datos y objetos (5.ª ed.). McGraw-Hill.",
        "Krawczyk, H., Bellare, M., & Canetti, R. (1997). HMAC: Keyed-hashing for message authentication (RFC 2104). IETF. https://www.rfc-editor.org/rfc/rfc2104",
        "Lutz, M. (2013). Learning Python (5.ª ed.). O'Reilly Media.",
        "Meta Open Source. (2025). React documentation. https://react.dev/",
        "Pydantic. (2025). Pydantic documentation. https://docs.pydantic.dev/",
        "Python Software Foundation. (2025). Documentación de Python 3: clases. https://docs.python.org/es/3/tutorial/classes.html",
        "Ramírez, S. (2025). FastAPI documentation. https://fastapi.tiangolo.com/",
        "Sommerville, I. (2011). Ingeniería de software (9.ª ed.). Pearson Educación.",
        "SQLAlchemy. (2025). SQLAlchemy 2.0 documentation. https://docs.sqlalchemy.org/en/20/",
        "The PostgreSQL Global Development Group. (2025). PostgreSQL documentation. https://www.postgresql.org/docs/",
    ]
    for t in refs:
        A(para(run(t), jc="left", left=567, first=-567, after=120, line=300))

    # =====================================================================
    # ANEXOS
    # =====================================================================
    A(h1("ANEXOS"))
    A(h3("Anexo A. Foto del participante"))
    A(caption("fig", "Integrante del proyecto: Jesús Martín Marroquín Torres"))
    A(placeholder("foto de Jesús Martín Marroquín Torres"))

    A(h3("Anexo B. Pantallas de ejecución"))
    A(P("Evidencias del sistema en funcionamiento: la ejecución de la suite de pruebas automáticas y la "
        "especificación OpenAPI que FastAPI genera a partir del código."))
    A(caption("fig", "Ejecución de las pruebas automáticas del backend: 521 aprobadas"))
    A(imagen("capturas/B1_pruebas.png", 15))
    A(caption("fig", "Especificación OpenAPI de la API (210 operaciones)"))
    A(imagen("capturas/B2_api_docs.png", 15.5))

    A(h3("Anexo C. Diagramas"))
    A(P("Los diagramas del informe (AS IS/TO BE en la sección 1.3, flujo del examen en la 2.1, arquitectura y "
        "clases en la 3.1) se incluyen en el cuerpo del documento. Sus archivos fuente se adjuntan en la carpeta "
        "docs/informe-final/diag del código fuente."))

    A(h3("Anexo D. Manuales y glosario"))
    A(P("El sistema incluye tres manuales, disponibles dentro de la aplicación (menú «Manual») y en la carpeta "
        "docs/ del código fuente: el **manual técnico del sistema** (instalación, arquitectura, modelo de datos, "
        "API y solución de problemas), el **manual de uso para docentes** y el **manual de uso para alumnos**."))
    A(caption("tab", "Glosario de términos"))
    A(tabla([
        ["Término", "Significado"],
        ["LMS", "Learning Management System: plataforma de gestión de cursos y aprendizaje."],
        ["API REST", "Interfaz que el frontend usa para comunicarse con el servidor mediante peticiones HTTP."],
        ["JWT", "JSON Web Token: token firmado que identifica al usuario en cada petición."],
        ["HMAC", "Firma de un mensaje con una clave secreta; se usa en los códigos de certificado."],
        ["Bloqueo secuencial", "Las lecciones se liberan en orden, al completar la anterior."],
        ["BORRADOR / PUBLICADO", "Estados de curso y examen: en edición o visible para los estudiantes."],
        ["Multiempresa", "Los datos de cada empresa o institución están aislados entre sí."],
        ["ORM", "Mapeo objeto-relacional: cada tabla de la base de datos se maneja como una clase."],
        ["Patrón Strategy", "Diseño en el que cada variante de un algoritmo es una clase intercambiable."],
    ], [2400, 6531], sz=20))
    A(fuente("Adaptado del glosario del manual técnico del sistema."))

    A(h3("Anexo E. Código fuente"))
    A(P("El código fuente completo se entrega comprimido junto con este informe. A continuación se incluyen los "
        "archivos más representativos."))
    A(codigo(leer("back/app/services/calificacion.py"), "D.1 back/app/services/calificacion.py — Calificadores (Strategy) y CalculadoraNotas"))
    A(codigo(leer("back/app/services/excepciones.py"), "D.2 back/app/services/excepciones.py — Jerarquía de excepciones del dominio"))
    A(codigo(leer("back/app/core/certificado_firma.py"), "D.3 back/app/core/certificado_firma.py — Firma HMAC de certificados"))
    A(codigo(leer("back/app/core/security_headers.py"), "D.4 back/app/core/security_headers.py — Middleware (herencia y sobreescritura)"))
    A(codigo(leer("back/app/models/alumno.py"), "D.5 back/app/models/alumno.py — Clase de dominio Alumno"))
    A(codigo(leer("back/app/core/login_attempts.py"), "D.6 back/app/core/login_attempts.py — Control de intentos de inicio de sesión"))
    return "".join(x)
