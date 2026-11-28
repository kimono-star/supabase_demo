import logging

import web

from mvc.models.model_sesiones import ModelSesiones

logger = logging.getLogger(__name__)

_sesion: web.session.Session | None = None


def iniciar_sesiones(app: web.application) -> web.session.Session:
    """Crea el gestor de sesiones de web.py (se llama una vez desde app.py)."""
    global _sesion
    web.config.session_parameters["samesite"] = "Lax"
    _sesion = web.session.Session(
        app,
        web.session.DiskStore("sessions"),
        initializer={"token": None, "email": None},
    )
    return _sesion


def obtener_sesion() -> web.session.Session:
    if _sesion is None:
        raise RuntimeError("Las sesiones no se han inicializado")
    return _sesion


def sesion_activa() -> bool:
    """True si hay token en la sesión y existe en sesiones_abiertas (RNT01)."""
    try:
        token = getattr(obtener_sesion(), "token", None)
        if not token:
            return False
        return ModelSesiones().existeToken(token)
    except Exception as error:
        logger.error(f"ERROR 150: {error}")
        return False


def proteger() -> None:
    """Redirige a login si la sesión no es válida. Va al inicio de cada controlador."""
    if not sesion_activa():
        try:
            obtener_sesion().kill()
        except Exception as error:
            logger.error(f"ERROR 151: {error}")
        raise redirigir("/login")


def redirigir(ruta: str) -> web.HTTPError:
    """Redirección 303 con Location relativo (funciona detrás del proxy de Codespaces)."""
    return web.HTTPError("303 See Other", {"Location": ruta})
