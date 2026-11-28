import logging
from typing import Any

import web

from mvc.controllers.sesion_web import proteger
from mvc.controllers.vistas import render
from mvc.models.model_contactos import ModelContactos
from mvc.models.model_fotos import FOTO_POR_DEFECTO, ModelFotos, extraer_archivo
from mvc.models.validaciones import validarContacto

logger = logging.getLogger(__name__)

MENSAJE_FOTO = "No fue posible guardar la imagen (formatos .jpg, .jpeg, .png, .webp; máximo 5 MB)"
VACIOS: dict[str, str] = {"nombre": "", "email": "", "telefono": ""}


class InsertarContacto:

    def GET(self) -> Any:
        proteger()
        return render.insertar_contacto("", VACIOS)

    def POST(self) -> Any:
        proteger()
        try:
            datos = web.input(nombre="", email="", telefono="", foto={})
            valores = {
                "nombre": datos.nombre.strip(),
                "email": datos.email.strip(),
                "telefono": datos.telefono.strip(),
            }
            error = validarContacto(**valores)
            if error:
                return render.insertar_contacto(error, valores)

            fotos = ModelFotos()
            foto_guardada: str = FOTO_POR_DEFECTO
            nombre_archivo, contenido = extraer_archivo(datos.foto)
            if nombre_archivo:
                guardada = fotos.guardarFoto(nombre_archivo, contenido)
                if guardada is None:
                    return render.insertar_contacto(MENSAJE_FOTO, valores)
                foto_guardada = guardada

            if not ModelContactos().insertarContacto(
                valores["nombre"], valores["email"], valores["telefono"], foto_guardada
            ):
                fotos.eliminarFoto(foto_guardada)
                return render.mensaje("No fue posible insertar el contacto", True)
            return render.mensaje("Contacto insertado correctamente")
        except web.HTTPError:
            raise
        except Exception as error:
            logger.error(f"ERROR 172: {error}")
            return render.mensaje("Ocurrió un error al insertar el contacto", True)
