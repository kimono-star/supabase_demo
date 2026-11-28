import logging
from typing import Any

import web

from mvc.controllers.contacto_firmado import obtener_contacto_firmado
from mvc.controllers.sesion_web import proteger
from mvc.controllers.vistas import render
from mvc.models.model_contactos import ModelContactos
from mvc.models.model_fotos import ModelFotos, extraer_archivo
from mvc.models.validaciones import validarContacto

logger = logging.getLogger(__name__)

MENSAJE_FOTO = "No fue posible guardar la imagen (formatos .jpg, .jpeg, .png, .webp; máximo 5 MB)"


class ActualizarContacto:

    def GET(self) -> Any:
        proteger()
        try:
            datos = web.input(id=None)
            contacto = obtener_contacto_firmado(datos.id)
            if contacto is None:
                return render.mensaje("Contacto no encontrado", True)
            return render.actualizar_contacto("", contacto, datos.id)
        except web.HTTPError:
            raise
        except Exception as error:
            logger.error(f"ERROR 173: {error}")
            return render.mensaje("Contacto no encontrado", True)

    def POST(self) -> Any:
        proteger()
        try:
            datos = web.input(id=None, nombre="", email="", telefono="", foto={})

            # Se valida de nuevo la firma antes de modificar cualquier dato
            contacto = obtener_contacto_firmado(datos.id)
            if contacto is None:
                return render.mensaje("Contacto no encontrado", True)

            valores = {
                "nombre": datos.nombre.strip(),
                "email": datos.email.strip(),
                "telefono": datos.telefono.strip(),
            }
            error = validarContacto(**valores)
            if error:
                contacto.update(valores)
                return render.actualizar_contacto(error, contacto, datos.id)

            fotos = ModelFotos()
            foto_anterior = contacto.get("foto")
            foto_nueva: str | None = None
            nombre_archivo, contenido = extraer_archivo(datos.foto)
            if nombre_archivo:  # La foto solo cambia si se cargó una nueva
                foto_nueva = fotos.guardarFoto(nombre_archivo, contenido)
                if foto_nueva is None:
                    contacto.update(valores)
                    return render.actualizar_contacto(MENSAJE_FOTO, contacto, datos.id)

            if not ModelContactos().actualizarContacto(
                int(contacto["id_contacto"]),
                valores["nombre"], valores["email"], valores["telefono"],
                foto_nueva,
            ):
                fotos.eliminarFoto(foto_nueva)
                return render.mensaje("No fue posible actualizar el contacto", True)

            if foto_nueva is not None:
                fotos.eliminarFoto(foto_anterior)  # Omite la imagen por defecto
            return render.mensaje("Contacto actualizado correctamente")
        except web.HTTPError:
            raise
        except Exception as error:
            logger.error(f"ERROR 174: {error}")
            return render.mensaje("Ocurrió un error al actualizar el contacto", True)
