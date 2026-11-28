# Agenda Segura (web.py + Supabase)

Aplicación web MVC con login, sesiones validadas contra Supabase y URLs firmadas con HMAC-SHA256.

## Puesta en marcha
1. `pip install -r requirements.txt` (Python 3.12)
2. Copia `.env.example` a `.env` y escribe tu `SUPABASE_URL` y `SUPABASE_KEY`.
3. Ejecuta `sql/agenda_segura.sql` en el SQL Editor de Supabase.
4. En Supabase > Authentication > Users crea un usuario (email y contraseña).
5. `python app.py` y abre http://localhost:8080/login
