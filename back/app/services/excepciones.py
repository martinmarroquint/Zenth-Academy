# app/services/excepciones.py
# =====================================================
# JERARQUÍA DE EXCEPCIONES DEL DOMINIO
#
# Todas heredan de ZenthError, que a su vez hereda de HTTPException:
# FastAPI las convierte en la respuesta HTTP adecuada sin código extra,
# y el resto del programa puede capturarlas por categoría
# (except RecursoNoEncontradoError: ...).
#
# Conceptos POO: herencia multinivel, sobreescritura de __init__ y __str__,
# atributos de clase redefinidos en cada subclase (polimorfismo).
# =====================================================

from typing import Optional

from fastapi import HTTPException, status


class ZenthError(HTTPException):
    """Clase base de los errores de negocio de Zenth Academy.

    Cada subclase redefine ``codigo_http`` y ``mensaje_defecto``; así basta con
    ``raise ExamenNoEncontradoError()`` para obtener un 404 con un mensaje claro.
    """

    codigo_http: int = status.HTTP_400_BAD_REQUEST
    mensaje_defecto: str = "No se pudo completar la operación"

    def __init__(self, mensaje: Optional[str] = None):
        # Sobreescritura del constructor: fija el código y el mensaje según la subclase
        super().__init__(status_code=self.codigo_http, detail=mensaje or self.mensaje_defecto)

    @property
    def mensaje(self) -> str:
        """Mensaje que se muestra al usuario."""
        return str(self.detail)

    def __str__(self) -> str:
        return f"[{self.status_code}] {self.detail}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.detail!r})"


# ---------------------------------------------------------------- 404

class RecursoNoEncontradoError(ZenthError):
    """El recurso solicitado no existe (HTTP 404)."""
    codigo_http = status.HTTP_404_NOT_FOUND
    mensaje_defecto = "Recurso no encontrado"


class ExamenNoEncontradoError(RecursoNoEncontradoError):
    mensaje_defecto = "Examen no encontrado"


class GrupoNoEncontradoError(RecursoNoEncontradoError):
    mensaje_defecto = "Grupo no encontrado"


# ---------------------------------------------------------------- 403

class AccesoDenegadoError(ZenthError):
    """El usuario no tiene permiso sobre el recurso (HTTP 403)."""
    codigo_http = status.HTTP_403_FORBIDDEN
    mensaje_defecto = "No tienes acceso a este recurso"


# ---------------------------------------------------------------- 400 (reglas del examen)

class ReglaExamenError(ZenthError):
    """Se incumplió una regla del examen (HTTP 400)."""
    mensaje_defecto = "El examen no está disponible"


class IntentosAgotadosError(ReglaExamenError):
    mensaje_defecto = "Límite de intentos alcanzado"


class PlazoExpiradoError(ReglaExamenError):
    mensaje_defecto = "El plazo para entregar el examen ha expirado"


# ---------------------------------------------------------------- 429

class LoginBloqueadoError(ZenthError):
    """Demasiados intentos fallidos de inicio de sesión (HTTP 429)."""
    codigo_http = status.HTTP_429_TOO_MANY_REQUESTS
    mensaje_defecto = "Demasiados intentos fallidos. Intenta más tarde."
