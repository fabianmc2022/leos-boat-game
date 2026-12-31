-- Takes back 2026-12-31-names-in-world-list.sql. Worlds, homes and saved progress stay.
-- Build 2026.12.31-7 keeps working after this: it then shows colors and a count without names.
begin;
drop function if exists public.list_worlds_seen(text, jsonb);
drop function if exists public.join_world_named(uuid, text, integer, integer, text);
alter table public.players drop column if exists name;
alter table public.worlds drop column if exists visit_key;
notify pgrst, 'reload schema';
commit;
