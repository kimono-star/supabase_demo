import os

from dotenv import load_dotenv
from supabase import Client, create_client

# Lee SUPABASE_URL y SUPABASE_KEY del archivo .env
load_dotenv()


def crear_cliente() -> Client:
    """Crea un cliente de Supabase con las variables de entorno."""
    url: str = os.environ.get("SUPABASE_URL", "")
    llave: str = os.environ.get("SUPABASE_KEY", "")
    return create_client(url, llave)
