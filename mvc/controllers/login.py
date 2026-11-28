import logging
from typing import Any

import web

from mvc.controllers.sesion_web import obtener_sesion, redirigir, sesion_activa
from mvc.controllers.vistas import render
from mvc.models.auth_user import AuthUsers
from mvc.models.model_sesiones import ModelSesiones

logger = logging.getLogger(__name__)

MENSAJE_CREDENCIALES = "Credenciales incorrectas, verifique sus datos"


class Login:

    def GET(self) -> Any:
        if sesion_activa():
            raise redirigir("/")
        return render.login("")

    def POST(self) -> Any:
        try:
            datos = web.input(email="", password="")
            email: str = datos.email.strip()
            if not email or not datos.password:
                return render.login(MENSAJE_CREDENCIALES)

            token = AuthUsers().iniciarSesion(email, datos.password)
            if token is None:
                return render.login(MENSAJE_CREDENCIALES)

            if not ModelSesiones().registrarToken(token):
                return render.login("No fue posible abrir la sesión, intente de nuevo")

            sesion = obtener_sesion()
            sesion.token = token
            sesion.email = email
            raise redirigir("/")
        except web.HTTPError:
            raise
        except Exception as error:
            logger.error(f"ERROR 160: {error}")
            return render.login("Ocurrió un error inesperado, intente de nuevo")
