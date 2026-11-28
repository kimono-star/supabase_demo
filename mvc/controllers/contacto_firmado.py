from typing import Any

from mvc.models.model_contactos import ModelContactos
from mvc.models.seguridad import verificarIdFirmado


def obtener_contacto_firmado(valor: str | None) -> dict[str, Any] | None:
    """Verifica 'id_contacto:HASH' y devuelve el contacto, o None si no es válido."""
    id_contacto = verificarIdFirmado(valor)
    if id_contacto is None:
        return None
    return ModelContactos().buscarContacto(id_contacto)
