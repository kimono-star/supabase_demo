import logging
from typing import Any

import web

from mvc.controllers.sesion_web import proteger
from mvc.controllers.vistas import render
from mvc.models.model_contactos import ModelContactos
from mvc.models.seguridad import firmarId

logger = logging.getLogger(__name__)


class ListaContactos:

    def GET(self) -> Any:
        proteger()
        try:
            contactos = ModelContactos().obtenerContactos()
            for contacto in contactos:
                # El id numérico nunca se expone sin firma: id_contacto:HASH
                contacto["id_firmado"] = firmarId(int(contacto["id_contacto"]))
            return render.lista_contactos(contactos)
        except web.HTTPError:
            raise
        except Exception as error:
            logger.error(f"ERROR 170: {error}")
            return render.mensaje("No fue posible cargar la lista de contactos", True)
