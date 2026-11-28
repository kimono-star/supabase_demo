import logging

from supabase import Client

from mvc.models.conexion import crear_cliente

logger = logging.getLogger(__name__)


class AuthUsers:

    def __init__(self) -> None:
        self.supabase: Client | None = None
        try:
            self.supabase = crear_cliente()
        except Exception as error:
            logger.error(f"ERROR 100: {error}")

    def iniciarSesion(self, email: str, password: str) -> str | None:
        """Devuelve el token JWT de la sesión o None si las credenciales fallan."""
        try:
            if self.supabase is None:
                return None
            respuesta = self.supabase.auth.sign_in_with_password(
                {"email": email, "password": password}
            )
            if respuesta.session is None:
                return None
            return str(respuesta.session.access_token)
        except Exception as error:
            logger.error(f"ERROR 101: {error}")
            return None

    def registrarUsuario(self, email: str, password: str) -> str | None:
        """Registra un usuario nuevo y devuelve su id."""
        try:
            if self.supabase is None:
                return None
            respuesta = self.supabase.auth.sign_up({"email": email, "password": password})
            if respuesta.user is None:
                return None
            return str(respuesta.user.id)
        except Exception as error:
            logger.error(f"ERROR 102: {error}")
            return None
