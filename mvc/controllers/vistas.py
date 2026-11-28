import os

import web

from mvc.models.model_fotos import url_foto

DIRECTORIO_VISTAS: str = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "views"
)

# Motor de plantillas integrado de web.py; url_foto queda disponible en las vistas
render = web.template.render(DIRECTORIO_VISTAS, base="template", globals={"url_foto": url_foto})
