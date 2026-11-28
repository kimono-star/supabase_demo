-- Esquema de la práctica Agenda Segura (ejecutar en Supabase > SQL Editor)

create table if not exists public.contactos (
    id_contacto bigint generated always as identity primary key,
    nombre      text not null,
    email       text not null,
    telefono    text not null,
    foto        text default 'default.png'
);

create table if not exists public.sesiones_abiertas (
    token text not null
);

-- Si ya tenías la tabla del demo (columna "id" y sin foto), en lugar de crearla usa:
--   alter table public.contactos rename column id to id_contacto;
--   alter table public.contactos add column foto text default 'default.png';
--   update public.contactos set foto = 'default.png' where foto is null;

-- Políticas para que la llave de SUPABASE_KEY pueda leer y escribir (solo para la práctica)
alter table public.contactos enable row level security;
alter table public.sesiones_abiertas enable row level security;

create policy "practica_contactos" on public.contactos
    for all to anon, authenticated using (true) with check (true);

create policy "practica_sesiones" on public.sesiones_abiertas
    for all to anon, authenticated using (true) with check (true);
