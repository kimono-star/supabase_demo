import logging
from typing import Any

from supabase import Client

from mvc.models.conexion import crear_cliente

logger = logging.getLogger(__name__)


class ModelContactos:
    """Acceso a la tabla contactos (consultas parametrizadas del SDK de Supabase)."""

    def __init__(self) -> None:
        self.supabase: Client | None = None
        try:
            self.supabase = crear_cliente()
        except Exception as error:
            logger.error(f"ERROR 120: {error}")

    def obtenerContactos(self) -> list[dict[str, Any]]:
        try:
            if self.supabase is None:
                return []
            respuesta = (
                self.supabase.table("contactos")
                .select("id_contacto, nombre, email, telefono, foto")
                .order("id_contacto")
                .execute()
            )
            return list(respuesta.data)
        except Exception as error:
            logger.error(f"ERROR 121: {error}")
            return []

    def buscarContacto(self, id_contacto: int) -> dict[str, Any] | None:
        try:
            if self.supabase is None:
                return None
            respuesta = (
                self.supabase.table("contactos")
                .select("*")
                .eq("id_contacto", id_contacto)
                .execute()
            )
            return dict(respuesta.data[0]) if respuesta.data else None
        except Exception as error:
            logger.error(f"ERROR 122: {error}")
            return None

    def insertarContacto(self, nombre: str, email: str, telefono: str, foto: str) -> bool:
        try:
            if self.supabase is None:
                return False
            self.supabase.table("contactos").insert(
                {"nombre": nombre, "email": email, "telefono": telefono, "foto": foto}
            ).execute()
            return True
        except Exception as error:
            logger.error(f"ERROR 123: {error}")
            return False

    def actualizarContacto(
        self, id_contacto: int, nombre: str, email: str, telefono: str, foto: str | None
    ) -> bool:
        """Actualiza los datos; la foto solo cambia si se recibe un nombre nuevo."""
        try:
            if self.supabase is None:
                return False
            cambios: dict[str, Any] = {"nombre": nombre, "email": email, "telefono": telefono}
            if foto is not None:
                cambios["foto"] = foto
            self.supabase.table("contactos").update(cambios).eq(
                "id_contacto", id_contacto
            ).execute()
            return True
        except Exception as error:
            logger.error(f"ERROR 124: {error}")
            return False

    def borrarContacto(self, id_contacto: int) -> bool:
        try:
            if self.supabase is None:
                return False
            self.supabase.table("contactos").delete().eq("id_contacto", id_contacto).execute()
            return True
        except Exception as error:
            logger.error(f"ERROR 125: {error}")
            return False
