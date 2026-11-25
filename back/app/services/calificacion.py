# app/services/calificacion.py
# =====================================================
# CALIFICACIÓN AUTOMÁTICA DE EXÁMENES (patrón Strategy)
#
# - CalificadorPregunta (clase abstracta) define el algoritmo común
#   (método plantilla `calificar`) y deja a cada subclase la regla propia
#   de su tipo de pregunta (`_evaluar`, método abstracto sobrescrito).
# - FabricaCalificadores elige el calificador según el tipo (polimorfismo).
# - CalculadoraNotas acumula los resultados con atributos privados,
#   propiedades de solo lectura y sobrecarga de operadores.
#
# Conceptos POO: abstracción, herencia, sobreescritura, polimorfismo,
# encapsulamiento, sobrecarga (singledispatchmethod y operadores).
# =====================================================

import logging
import traceback
from abc import ABC, abstractmethod
from functools import singledispatchmethod
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)


# =====================================================
# RESULTADO DE UNA PREGUNTA
# =====================================================

class ResultadoPregunta:
    """Resultado inmutable de calificar una pregunta."""

    __slots__ = ("_indice", "_tipo", "_puntos", "_obtenidos", "_correcta", "_calificable")

    def __init__(self, indice: int, tipo: str, puntos: float, obtenidos: float,
                 correcta: Optional[bool], calificable: bool = True):
        self._indice = indice
        self._tipo = tipo
        self._puntos = puntos
        self._obtenidos = obtenidos
        self._correcta = correcta
        self._calificable = calificable

    # Propiedades de solo lectura (encapsulamiento)
    @property
    def indice(self) -> int:
        return self._indice

    @property
    def puntos(self) -> float:
        return self._puntos

    @property
    def obtenidos(self) -> float:
        return self._obtenidos

    @property
    def correcta(self) -> Optional[bool]:
        return self._correcta

    @property
    def calificable(self) -> bool:
        return self._calificable

    def a_dict(self) -> Dict[str, Any]:
        """Formato que devuelve la API en `detalle_preguntas`."""
        return {
            "indice": self._indice,
            "tipo": self._tipo,
            "puntos": self._puntos,
            "puntos_obtenidos": round(self._obtenidos, 2),
            "correcta": self._correcta,
        }

    def __repr__(self) -> str:
        return f"<ResultadoPregunta #{self._indice} {self._tipo}: {self._obtenidos}/{self._puntos}>"


# =====================================================
# ESTRATEGIAS DE CALIFICACIÓN
# =====================================================

class CalificadorPregunta(ABC):
    """Clase abstracta: algoritmo común para calificar cualquier pregunta."""

    #: Si es False la pregunta no suma al puntaje total (ensayo, encuestas).
    calificable: bool = True

    def calificar(self, indice: int, pregunta, respuesta, mapping: Optional[dict] = None) -> ResultadoPregunta:
        """Método plantilla: obtiene los puntos y delega la regla en `_evaluar`.

        Si la respuesta tiene un formato inesperado, la pregunta vale 0 puntos
        pero el examen se sigue calificando (no se interrumpe).
        """
        if not self.calificable:
            return ResultadoPregunta(indice, pregunta.tipo, 0, 0, None, calificable=False)

        pts = pregunta.puntos if pregunta.puntos is not None else 0
        try:
            obtenidos, correcta = self._evaluar(pregunta, respuesta, pts, mapping or {})
        except (ValueError, TypeError, KeyError, AttributeError):
            logger.warning(f"Error evaluando pregunta {indice} tipo {pregunta.tipo}: {traceback.format_exc()}")
            obtenidos, correcta = 0, False
        return ResultadoPregunta(indice, pregunta.tipo, pts, obtenidos, correcta)

    @abstractmethod
    def _evaluar(self, pregunta, respuesta, pts: float, mapping: dict) -> Tuple[float, bool]:
        """Devuelve (puntos obtenidos, ¿totalmente correcta?). Cada subclase la sobrescribe."""

    @staticmethod
    def _proporcional(correctas: int, total: int, pts: float) -> Tuple[float, bool]:
        """Puntaje parcial: proporción de aciertos sobre el puntaje de la pregunta."""
        return round(correctas / total * pts, 2), correctas == total


class CalificadorNoCalificable(CalificadorPregunta):
    """Ensayo y encuestas: no suman al total (requieren revisión o son de opinión)."""
    calificable = False

    def _evaluar(self, pregunta, respuesta, pts, mapping):  # pragma: no cover - nunca se llama
        return 0, False


class CalificadorSinRegla(CalificadorPregunta):
    """Tipo desconocido: cuenta en el total pero no otorga puntos."""

    def _evaluar(self, pregunta, respuesta, pts, mapping):
        return 0, False


class CalificadorOpcionMultiple(CalificadorPregunta):
    def _evaluar(self, pregunta, respuesta, pts, mapping):
        if respuesta is not None and pregunta.respuesta_correcta is not None:
            if int(respuesta) == int(pregunta.respuesta_correcta):
                return pts, True
        return 0, False


class CalificadorVerdaderoFalso(CalificadorPregunta):
    def _evaluar(self, pregunta, respuesta, pts, mapping):
        afirmaciones = pregunta.afirmaciones
        if isinstance(respuesta, list) and afirmaciones and len(afirmaciones) > 0:
            correctas = sum(1 for j, af in enumerate(afirmaciones)
                            if j < len(respuesta) and respuesta[j] == af.get('esVerdadero', False))
            return self._proporcional(correctas, len(afirmaciones), pts)
        return 0, False


class CalificadorRelacionar(CalificadorPregunta):
    def _evaluar(self, pregunta, respuesta, pts, mapping):
        if not (isinstance(respuesta, dict) and pregunta.columna_a):
            return 0, False
        col_a = [a for a in pregunta.columna_a if a and a.strip()]
        total_pares = len(col_a)
        if total_pares == 0:
            return 0, False
        # Des-barajado: la columna B se mostró en orden aleatorio
        orden_b = mapping.get('_orden_columna_b')
        respuesta_des = respuesta
        if orden_b and isinstance(orden_b, list):
            respuesta_des = {}
            for k, v in respuesta.items():
                if isinstance(v, int) and 0 <= v < len(orden_b):
                    respuesta_des[k] = orden_b[v]
                else:
                    respuesta_des[k] = v
        correctas = sum(1 for j in range(total_pares)
                        if str(j) in respuesta_des and respuesta_des[str(j)] == j)
        return self._proporcional(correctas, total_pares, pts)


class CalificadorCompletar(CalificadorPregunta):
    def _evaluar(self, pregunta, respuesta, pts, mapping):
        if not (pregunta.frases and isinstance(respuesta, list)):
            return 0, False
        espacios = []
        for frase in pregunta.frases:
            for seg in (frase.get('segmentos') or []):
                if seg.get('tipo') == 'espacio':
                    espacios.append(seg.get('respuesta') or '')
        if not espacios:
            return 0, False
        correctas = sum(1 for j, esp in enumerate(espacios)
                        if j < len(respuesta)
                        and str(respuesta[j] or '').lower().strip() == str(esp or '').lower().strip())
        return self._proporcional(correctas, len(espacios), pts)


class CalificadorOrdenamiento(CalificadorPregunta):
    def _evaluar(self, pregunta, respuesta, pts, mapping):
        if not (isinstance(respuesta, list) and pregunta.elementos):
            return 0, False
        elementos = [e for e in pregunta.elementos if e and str(e).strip()]
        total_elem = len(elementos)
        if total_elem == 0:
            return 0, False
        # Des-barajado: los elementos se mostraron en orden aleatorio
        orden_el = mapping.get('_orden_elementos')
        respuesta_des = respuesta
        if orden_el and isinstance(orden_el, list) and len(respuesta) == len(orden_el):
            respuesta_des = [0] * len(orden_el)
            for pos_barajada, valor in enumerate(respuesta):
                if pos_barajada < len(orden_el):
                    respuesta_des[orden_el[pos_barajada]] = valor
        correctas = sum(1 for j in range(total_elem)
                        if j < len(respuesta_des) and respuesta_des[j] == j + 1)
        return self._proporcional(correctas, total_elem, pts)


class CalificadorRespuestaCorta(CalificadorPregunta):
    def _evaluar(self, pregunta, respuesta, pts, mapping):
        aceptadas = [pregunta.respuesta_corta or '']
        if pregunta.respuestas_alternativas:
            aceptadas.extend(pregunta.respuestas_alternativas)
        validas = [str(r).lower().strip() for r in aceptadas if r and str(r).strip()]
        if validas and str(respuesta or '').lower().strip() in validas:
            return pts, True
        return 0, False


class FabricaCalificadores:
    """Devuelve el calificador adecuado para cada tipo de pregunta."""

    _no_calificable = CalificadorNoCalificable()
    _por_defecto = CalificadorSinRegla()
    _registro: Dict[str, CalificadorPregunta] = {
        'opcion_multiple': CalificadorOpcionMultiple(),
        'verdadero_falso': CalificadorVerdaderoFalso(),
        'relacionar': CalificadorRelacionar(),
        'completar': CalificadorCompletar(),
        'ordenamiento': CalificadorOrdenamiento(),
        'respuesta_corta': CalificadorRespuestaCorta(),
        'ensayo': _no_calificable,
        'likert': _no_calificable,
        'estrellas': _no_calificable,
        'escala_numerica': _no_calificable,
    }

    @classmethod
    def obtener(cls, tipo: str) -> CalificadorPregunta:
        return cls._registro.get(tipo, cls._por_defecto)

    @classmethod
    def tipos_soportados(cls) -> List[str]:
        return sorted(cls._registro)


# =====================================================
# CALCULADORA DE NOTAS
# =====================================================

class CalculadoraNotas:
    """Acumula los resultados de un examen y calcula la calificación (0–100 %).

    Los acumuladores son privados (name mangling ``__``) y solo se leen
    mediante propiedades, de modo que nadie puede alterar la nota desde fuera.
    """

    def __init__(self):
        self.__total_puntos = 0
        self.__puntos_obtenidos = 0
        self.__correctas = 0
        self.__detalle: List[ResultadoPregunta] = []

    # ------------------------------------------------ sobrecarga de registrar()

    @singledispatchmethod
    def registrar(self, resultado) -> "CalculadoraNotas":
        """Registra un resultado. Acepta un ResultadoPregunta o una lista de ellos."""
        raise TypeError(f"No se puede registrar un objeto de tipo {type(resultado).__name__}")

    @registrar.register(ResultadoPregunta)
    def _(self, resultado):
        self.__detalle.append(resultado)
        if resultado.calificable:
            self.__total_puntos += resultado.puntos
            self.__puntos_obtenidos += resultado.obtenidos
            if resultado.correcta:
                self.__correctas += 1
        return self

    @registrar.register(list)
    def _(self, resultados):
        for r in resultados:
            self.registrar(r)
        return self

    # ------------------------------------------------ propiedades (solo lectura)

    @property
    def total_puntos(self) -> float:
        return self.__total_puntos

    @property
    def puntos_obtenidos(self) -> float:
        return self.__puntos_obtenidos

    @property
    def correctas(self) -> int:
        return self.__correctas

    @property
    def calificacion(self) -> float:
        """Porcentaje obtenido, redondeado a 2 decimales (0 si no hay puntos)."""
        if self.__total_puntos > 0:
            return round(self.__puntos_obtenidos / self.__total_puntos * 100, 2)
        return 0

    def aprobado(self, puntaje_aprobacion: float) -> bool:
        """¿La calificación alcanza el porcentaje mínimo de aprobación?"""
        return self.calificacion >= puntaje_aprobacion

    # ------------------------------------------------ sobrecarga de operadores

    def __add__(self, otra: "CalculadoraNotas") -> "CalculadoraNotas":
        """Une dos calculadoras (por ejemplo, dos secciones de un examen)."""
        if not isinstance(otra, CalculadoraNotas):
            return NotImplemented
        return CalculadoraNotas().registrar(list(self.__detalle) + list(otra.__detalle))

    def __eq__(self, otra) -> bool:
        if not isinstance(otra, CalculadoraNotas):
            return NotImplemented
        return self.calificacion == otra.calificacion

    def __lt__(self, otra: "CalculadoraNotas") -> bool:
        """Permite ordenar intentos y obtener el mejor con max()."""
        if not isinstance(otra, CalculadoraNotas):
            return NotImplemented
        return self.calificacion < otra.calificacion

    __hash__ = None  # mutable: no se usa como clave de diccionario

    def __len__(self) -> int:
        return len(self.__detalle)

    def __str__(self) -> str:
        return f"{self.__puntos_obtenidos}/{self.__total_puntos} puntos ({self.calificacion} %)"

    # ------------------------------------------------ salida

    def a_dict(self, total_preguntas: Optional[int] = None) -> Dict[str, Any]:
        """Formato de respuesta de la API."""
        return {
            "total_puntos": round(self.__total_puntos, 2),
            "puntos_obtenidos": round(self.__puntos_obtenidos, 2),
            "correctas": self.__correctas,
            "total_preguntas": len(self.__detalle) if total_preguntas is None else total_preguntas,
            "calificacion": self.calificacion,
            "detalle_preguntas": [r.a_dict() for r in self.__detalle],
        }


def calificar_examen(preguntas, respuestas_alumno: dict, mappings: Optional[dict] = None) -> CalculadoraNotas:
    """Recorre las preguntas, aplica a cada una su calificador y devuelve la calculadora."""
    mappings = mappings or {}
    calculadora = CalculadoraNotas()
    for i, pregunta in enumerate(preguntas):
        calificador = FabricaCalificadores.obtener(pregunta.tipo)
        respuesta = respuestas_alumno.get(str(i))
        calculadora.registrar(calificador.calificar(i, pregunta, respuesta, mappings.get(i, {})))
    return calculadora
