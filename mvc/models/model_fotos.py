import logging
import os
import re
import time
from typing import Any

logger = logging.getLogger(__name__)

RAIZ: str = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIRECTORIO_FOTOS: str = os.path.join(RAIZ, "static", "fotos")
FOTO_POR_DEFECTO: str = "default.png"
EXTENSIONES_VALIDAS: tuple[str, ...] = (".jpg", ".jpeg", ".png", ".webp")
TAMANO_MAXIMO: int = 5 * 1024 * 1024  # 5 MB


def url_foto(nombre: str | None) -> str:
    """URL pública de la foto; usa la imagen por defecto si no hay una propia."""
    if not nombre or nombre == FOTO_POR_DEFECTO:
        return f"/static/{FOTO_POR_DEFECTO}"
    return f"/static/fotos/{nombre}"


def extraer_archivo(campo: Any) -> tuple[str, bytes]:
    """Obtiene (nombre, contenido) del campo file de web.input; ('', b'') si no hay."""
    nombre: str = getattr(campo, "filename", "") or ""
    contenido: bytes = getattr(campo, "value", b"") if nombre else b""
    return nombre, contenido


class ModelFotos:
    """Manejo de las fotografías en static/fotos/."""

    def extensionValida(self, nombre_archivo: str) -> bool:
        extension = os.path.splitext(nombre_archivo.lower())[1]
        return extension in EXTENSIONES_VALIDAS

    def guardarFoto(self, nombre_original: str, contenido: bytes) -> str | None:
        """Guarda la imagen con prefijo de timestamp y devuelve el nombre final."""
        try:
            if not self.extensionValida(nombre_original):
                return None
            if not contenido or len(contenido) > TAMANO_MAXIMO:
                return None
            base = os.path.basename(nombre_original.replace("\\", "/"))
            limpio = re.sub(r"[^A-Za-z0-9._-]", "_", base)
            nombre_final = f"{time.time_ns()}_{limpio}"
            os.makedirs(DIRECTORIO_FOTOS, exist_ok=True)
            with open(os.path.join(DIRECTORIO_FOTOS, nombre_final), "wb") as archivo:
                archivo.write(contenido)
            return nombre_final
        except Exception as error:
            logger.error(f"ERROR 130: {error}")
            return None

    def eliminarFoto(self, nombre: str | None) -> bool:
        """Elimina el archivo físico si existe y no es la imagen por defecto."""
        try:
            if not nombre or nombre == FOTO_POR_DEFECTO:
                return False
            ruta = os.path.join(DIRECTORIO_FOTOS, os.path.basename(nombre))
            if os.path.exists(ruta):
                os.remove(ruta)
                return True
            return False
        except Exception as error:
            logger.error(f"ERROR 131: {error}")
            return False
