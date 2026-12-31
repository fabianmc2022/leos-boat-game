-- Leo's Boat Game, Supabase project leos-games. For build 2026.12.31-7.
-- Adds player names to the world list, only for worlds a device has already played in.
-- Only adds things: the functions that older versions of the game use are not touched.
-- Way back: 2026-12-31-names-in-world-list-undo.sql
begin;

alter table public.players add column name text check (char_length(name) <= 12);

-- each world gets its own random key; a device receives it when it goes in, and shows it later to see names
alter table public.worlds add column visit_key text not null
  default replace(gen_random_uuid()::text || gen_random_uuid()::text, '-', '');

create function public.join_world_named(p_world uuid, p_token text, p_color integer, p_slot integer, p_name text)
returns table(ok boolean, reason text, colors integer[], slot integer, visit_key text)
language plpgsql security definer set search_path to ''
as $function$
declare r record; k text;
begin
  select * into r from public.join_world(p_world, p_token, p_color, p_slot);
  if r.ok then
    update public.players p
       set name = nullif(left(btrim(regexp_replace(coalesce(p_name, ''), '\s+', ' ', 'g')), 12), '')
     where p.token = p_token;
    select w.visit_key into k from public.worlds w where w.id = p_world;
  end if;
  return query select r.ok, r.reason, r.colors, r.slot, k;
end $function$;

-- p_seen: {"<world id>": "<key>"}. Without the right key a world shows colors and a count, no names.
create function public.list_worlds_seen(p_map text, p_seen jsonb)
returns table(id uuid, name text, players integer, colors integer[], names text[])
language sql stable security definer set search_path to ''
as $function$
  select w.id, w.name, count(p.token)::int,
         coalesce(array_agg(p.color::int order by p.slot) filter (where p.token is not null), '{}'),
         case when s.ok then coalesce(array_agg(coalesce(p.name, '') order by p.slot) filter (where p.token is not null), '{}') end
  from public.worlds w
  cross join lateral (select coalesce(p_seen ->> w.id::text = w.visit_key, false) as ok) s
  left join public.players p on p.world_id = w.id and p.last_seen > now() - interval '20 seconds'
  where w.map = p_map
  group by w.id, s.ok
  order by s.ok desc, 3 desc, w.created_at desc
  limit 40
$function$;

revoke all on function public.join_world_named(uuid, text, integer, integer, text) from public;
revoke all on function public.list_worlds_seen(text, jsonb) from public;
grant execute on function public.join_world_named(uuid, text, integer, integer, text) to anon, authenticated, service_role;
grant execute on function public.list_worlds_seen(text, jsonb) to anon, authenticated, service_role;

notify pgrst, 'reload schema';
commit;
