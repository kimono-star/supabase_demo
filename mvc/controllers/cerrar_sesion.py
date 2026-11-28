import logging

import web

from mvc.controllers.sesion_web import obtener_sesion, redirigir
from mvc.models.model_sesiones import ModelSesiones

logger = logging.getLogger(__name__)


class CerrarSesion:

    def GET(self) -> None:
        try:
            sesion = obtener_sesion()
            token = getattr(sesion, "token", None)
            if token:
                ModelSesiones().eliminarToken(token)
            sesion.kill()
        except Exception as error:
            logger.error(f"ERROR 161: {error}")
        raise redirigir("/login")
