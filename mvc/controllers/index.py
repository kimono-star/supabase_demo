import logging
from typing import Any

from mvc.controllers.sesion_web import obtener_sesion, proteger
from mvc.controllers.vistas import render

logger = logging.getLogger(__name__)


class Index:

    def GET(self) -> Any:
        proteger()
        email: str = getattr(obtener_sesion(), "email", "") or ""
        return render.index(email)
