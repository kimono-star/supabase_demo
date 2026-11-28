import re

PATRON_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PATRON_TELEFONO = re.compile(r"^[0-9+\-\s()]{7,20}$")


def validarContacto(nombre: str, email: str, telefono: str) -> str | None:
    """Devuelve un mensaje de error o None si los datos son válidos."""
    if not nombre.strip():
        return "El nombre es obligatorio"
    if len(nombre.strip()) > 100:
        return "El nombre es demasiado largo (máximo 100 caracteres)"
    if not PATRON_EMAIL.match(email.strip()):
        return "Ingrese un correo electrónico válido"
    if not PATRON_TELEFONO.match(telefono.strip()):
        return "Ingrese un teléfono válido (de 7 a 20 caracteres)"
    return None
