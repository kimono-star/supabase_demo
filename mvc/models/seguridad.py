import hashlib
import hmac
import logging

logger = logging.getLogger(__name__)

# NOTA: la especificación (RTT05) pide una clave hardcodeada. No es la mejor
# práctica: en un proyecto real debe vivir en una variable de entorno.
CLAVE_SECRETA: bytes = b"agenda-segura-clave-secreta-2026"


def calcularHash(id_contacto: int) -> str:
    """Firma HMAC-SHA256 (hexadecimal) del id del contacto."""
    return hmac.new(CLAVE_SECRETA, str(id_contacto).encode("utf-8"), hashlib.sha256).hexdigest()


def firmarId(id_contacto: int) -> str:
    """Devuelve el identificador firmado con el formato 'id_contacto:HASH'."""
    return f"{id_contacto}:{calcularHash(id_contacto)}"


def verificarIdFirmado(valor: str | None) -> int | None:
    """Devuelve el id original si la firma es válida; None si fue alterada."""
    try:
        if not valor:
            return None
        partes = valor.split(":")
        if len(partes) != 2:
            return None
        texto_id, firma = partes
        if not (texto_id.isascii() and texto_id.isdigit()):
            return None
        id_contacto = int(texto_id)
        esperado = calcularHash(id_contacto)
        if hmac.compare_digest(firma.encode("utf-8"), esperado.encode("utf-8")):
            return id_contacto
        return None
    except Exception as error:
        logger.error(f"ERROR 140: {error}")
        return None
