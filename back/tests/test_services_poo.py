# back/tests/test_services_poo.py
# =====================================================
# Pruebas de app/services: jerarquía de excepciones, calificadores
# (patrón Strategy) y CalculadoraNotas (encapsulamiento y sobrecarga).
# =====================================================

from types import SimpleNamespace

import pytest
from fastapi import HTTPException

from app.services.calificacion import (
    CalculadoraNotas,
    CalificadorOpcionMultiple,
    CalificadorPregunta,
    CalificadorSinRegla,
    FabricaCalificadores,
    ResultadoPregunta,
    calificar_examen,
)
from app.services.excepciones import (
    AccesoDenegadoError,
    ExamenNoEncontradoError,
    IntentosAgotadosError,
    LoginBloqueadoError,
    RecursoNoEncontradoError,
    ReglaExamenError,
    ZenthError,
)

pytestmark = pytest.mark.unit


def pregunta(tipo, puntos=1.0, **extra):
    return SimpleNamespace(tipo=tipo, puntos=puntos, **extra)


# =====================================================
# EXCEPCIONES
# =====================================================

class TestExcepciones:
    def test_heredan_de_http_exception(self):
        err = ExamenNoEncontradoError()
        assert isinstance(err, HTTPException)
        assert isinstance(err, RecursoNoEncontradoError)
        assert isinstance(err, ZenthError)

    def test_codigo_y_mensaje_por_defecto(self):
        err = ExamenNoEncontradoError()
        assert err.status_code == 404
        assert err.detail == "Examen no encontrado"
        assert err.mensaje == "Examen no encontrado"

    def test_mensaje_personalizado(self):
        err = AccesoDenegadoError("No estás inscrito en este curso")
        assert err.status_code == 403
        assert err.detail == "No estás inscrito en este curso"

    def test_str_sobrescrito(self):
        assert str(IntentosAgotadosError()) == "[400] Límite de intentos alcanzado"
        assert repr(IntentosAgotadosError()) == "IntentosAgotadosError('Límite de intentos alcanzado')"

    def test_captura_por_categoria(self):
        with pytest.raises(ReglaExamenError):
            raise IntentosAgotadosError()

    def test_login_bloqueado_es_429(self):
        assert LoginBloqueadoError("Bloqueado 15 min").status_code == 429


# =====================================================
# CALIFICADORES (polimorfismo)
# =====================================================

class TestCalificadores:
    def test_clase_abstracta_no_se_instancia(self):
        with pytest.raises(TypeError):
            CalificadorPregunta()

    def test_fabrica_devuelve_subclase_por_tipo(self):
        assert isinstance(FabricaCalificadores.obtener("opcion_multiple"), CalificadorOpcionMultiple)
        assert isinstance(FabricaCalificadores.obtener("tipo_inexistente"), CalificadorSinRegla)
        assert "respuesta_corta" in FabricaCalificadores.tipos_soportados()

    def test_cada_calificador_es_un_calificador_pregunta(self):
        for tipo in FabricaCalificadores.tipos_soportados():
            assert isinstance(FabricaCalificadores.obtener(tipo), CalificadorPregunta)

    def test_opcion_multiple_correcta(self):
        r = FabricaCalificadores.obtener("opcion_multiple").calificar(
            0, pregunta("opcion_multiple", 2, respuesta_correcta=1), 1)
        assert (r.obtenidos, r.correcta) == (2, True)

    def test_dato_invalido_vale_cero_sin_interrumpir(self):
        r = FabricaCalificadores.obtener("opcion_multiple").calificar(
            0, pregunta("opcion_multiple", 2, respuesta_correcta=1), "no-es-numero")
        assert (r.obtenidos, r.correcta, r.calificable) == (0, False, True)

    def test_ensayo_no_es_calificable(self):
        r = FabricaCalificadores.obtener("ensayo").calificar(0, pregunta("ensayo", 5), "texto")
        assert r.calificable is False
        assert r.a_dict()["correcta"] is None

    def test_verdadero_falso_parcial(self):
        p = pregunta("verdadero_falso", 4, afirmaciones=[
            {"esVerdadero": True}, {"esVerdadero": False}, {"esVerdadero": True}, {"esVerdadero": False}])
        r = FabricaCalificadores.obtener("verdadero_falso").calificar(0, p, [True, False, False, True])
        assert (r.obtenidos, r.correcta) == (2.0, False)


# =====================================================
# CALCULADORA DE NOTAS (encapsulamiento y sobrecarga)
# =====================================================

def resultado(obtenidos, puntos=10, correcta=None, indice=0):
    return ResultadoPregunta(indice, "opcion_multiple", puntos, obtenidos,
                             obtenidos == puntos if correcta is None else correcta)


class TestCalculadoraNotas:
    def test_calificacion_porcentaje(self):
        calc = CalculadoraNotas().registrar(resultado(7.5))
        assert calc.calificacion == 75.0
        assert calc.aprobado(60) is True
        assert calc.aprobado(80) is False

    def test_sin_puntos_calificacion_cero(self):
        assert CalculadoraNotas().calificacion == 0

    def test_atributos_privados(self):
        calc = CalculadoraNotas()
        with pytest.raises(AttributeError):
            calc.__total_puntos  # noqa: B018 - name mangling lo oculta
        with pytest.raises(AttributeError):
            calc.calificacion = 100  # propiedad de solo lectura

    def test_registrar_sobrecargado_acepta_lista(self):
        calc = CalculadoraNotas().registrar([resultado(10), resultado(0, indice=1)])
        assert len(calc) == 2
        assert calc.correctas == 1
        assert calc.calificacion == 50.0

    def test_registrar_rechaza_tipo_no_soportado(self):
        with pytest.raises(TypeError):
            CalculadoraNotas().registrar("7 puntos")

    def test_operador_suma(self):
        a = CalculadoraNotas().registrar(resultado(10))
        b = CalculadoraNotas().registrar(resultado(0))
        total = a + b
        assert (total.puntos_obtenidos, total.total_puntos, total.calificacion) == (10, 20, 50.0)
        assert len(a) == 1  # los operandos no se modifican

    def test_comparacion_y_max(self):
        bajo = CalculadoraNotas().registrar(resultado(4))
        alto = CalculadoraNotas().registrar(resultado(9))
        assert bajo < alto
        assert max([bajo, alto]) is alto
        assert CalculadoraNotas().registrar(resultado(9)) == alto

    def test_str(self):
        assert str(CalculadoraNotas().registrar(resultado(5))) == "5/10 puntos (50.0 %)"

    def test_calificar_examen_omite_encuestas_del_total(self):
        preguntas = [
            pregunta("opcion_multiple", 2, respuesta_correcta=0),
            pregunta("likert", 3),
            pregunta("respuesta_corta", 2, respuesta_corta="Lima", respuestas_alternativas=None),
        ]
        calc = calificar_examen(preguntas, {"0": 0, "1": 4, "2": " lima "})
        assert calc.total_puntos == 4
        assert calc.calificacion == 100.0
        assert len(calc.a_dict()["detalle_preguntas"]) == 3
