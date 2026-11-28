import logging

from supabase import Client

from mvc.models.conexion import crear_cliente

logger = logging.getLogger(__name__)


class ModelSesiones:
    """Acceso a la tabla sesiones_abiertas (tokens JWT vigentes)."""

    def __init__(self) -> None:
        self.supabase: Client | None = None
        try:
            self.supabase = crear_cliente()
        except Exception as error:
            logger.error(f"ERROR 110: {error}")

    def registrarToken(self, token: str) -> bool:
        try:
            if self.supabase is None:
                return False
            self.supabase.table("sesiones_abiertas").insert({"token": token}).execute()
            return True
        except Exception as error:
            logger.error(f"ERROR 111: {error}")
            return False

    def existeToken(self, token: str) -> bool:
        try:
            if self.supabase is None:
                return False
            respuesta = (
                self.supabase.table("sesiones_abiertas")
                .select("token")
                .eq("token", token)
                .limit(1)
                .execute()
            )
            return len(respuesta.data) > 0
        except Exception as error:
            logger.error(f"ERROR 112: {error}")
            return False

    def eliminarToken(self, token: str) -> bool:
        try:
            if self.supabase is None:
                return False
            self.supabase.table("sesiones_abiertas").delete().eq("token", token).execute()
            return True
        except Exception as error:
            logger.error(f"ERROR 113: {error}")
            return False
