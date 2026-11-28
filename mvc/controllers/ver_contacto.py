import logging
from typing import Any

import web

from mvc.controllers.contacto_firmado import obtener_contacto_firmado
from mvc.controllers.sesion_web import proteger
from mvc.controllers.vistas import render

logger = logging.getLogger(__name__)


class VerContacto:

    def GET(self) -> Any:
        proteger()
        try:
            datos = web.input(id=None)
            contacto = obtener_contacto_firmado(datos.id)
            if contacto is None:
                return render.mensaje("Contacto no encontrado", True)
            return render.ver_contacto(contacto)
        except web.HTTPError:
            raise
        except Exception as error:
            logger.error(f"ERROR 171: {error}")
            return render.mensaje("Contacto no encontrado", True)
