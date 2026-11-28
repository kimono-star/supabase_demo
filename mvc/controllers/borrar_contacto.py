import logging
from typing import Any

import web

from mvc.controllers.contacto_firmado import obtener_contacto_firmado
from mvc.controllers.sesion_web import proteger
from mvc.controllers.vistas import render
from mvc.models.model_contactos import ModelContactos
from mvc.models.model_fotos import ModelFotos

logger = logging.getLogger(__name__)


class BorrarContacto:

    def GET(self) -> Any:
        proteger()
        try:
            datos = web.input(id=None)
            contacto = obtener_contacto_firmado(datos.id)
            if contacto is None:
                return render.mensaje("Contacto no encontrado", True)
            return render.borrar_contacto(contacto, datos.id)
        except web.HTTPError:
            raise
        except Exception as error:
            logger.error(f"ERROR 175: {error}")
            return render.mensaje("Contacto no encontrado", True)

    def POST(self) -> Any:
        proteger()
        try:
            datos = web.input(id=None)

            # Se valida de nuevo la firma antes de borrar
            contacto = obtener_contacto_firmado(datos.id)
            if contacto is None:
                return render.mensaje("Contacto no encontrado", True)

            # Primero el registro: así nunca queda un registro apuntando a un archivo borrado
            if not ModelContactos().borrarContacto(int(contacto["id_contacto"])):
                return render.mensaje("No fue posible eliminar el contacto", True)

            ModelFotos().eliminarFoto(contacto.get("foto"))  # Omite la imagen por defecto
            return render.mensaje("Contacto eliminado correctamente")
        except web.HTTPError:
            raise
        except Exception as error:
            logger.error(f"ERROR 176: {error}")
            return render.mensaje("Ocurrió un error al eliminar el contacto", True)
