/* Leo's Boats: keeps the game on the device so it opens fast and works without Wi-Fi.
   Pages: network first (short wait), cached copy when offline or slow.
   Libraries and fonts from CDNs: cached copy first.
   Supabase (worlds, progress) is never cached. */
const PAGES = 'leo-pages-v1', LIBS = 'leo-libs-v1';
const LIB_URLS = [
  'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js',
  'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.119.0/dist/umd/supabase.js'
];
const PAGE_URLS = ['./', 'index.html', 'manifest.json', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png', 'favicon.svg', 'favicon-32.png'];

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const p = await caches.open(PAGES);
    await Promise.all(PAGE_URLS.map(u => p.add(u).catch(() => {})));
    const l = await caches.open(LIBS);
    await Promise.all(LIB_URLS.map(u => fetch(u, { mode: 'no-cors' }).then(r => l.put(u, r)).catch(() => {})));
    self.skipWaiting();
  })());
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k !== PAGES && k !== LIBS) await caches.delete(k);
    await self.clients.claim();
  })());
});

const withTimeout = (p, ms) => new Promise((res, rej) => { const t = setTimeout(() => rej(new Error('slow')), ms); p.then(v => { clearTimeout(t); res(v); }, e => { clearTimeout(t); rej(e); }); });

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (/supabase\.co$/.test(url.hostname)) return;              // live data: never cached
  if (url.searchParams.has('check')) return;                    // "New version ready?" check goes to the network
  const lib = /cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net|fonts\.(googleapis|gstatic)\.com/.test(url.hostname);
  if (lib) {
    e.respondWith((async () => {
      const c = await caches.open(LIBS), hit = await c.match(req, { ignoreVary: true }) || await c.match(url.href);
      if (hit) return hit;
      const r = await fetch(req);
      if (r && (r.ok || r.type === 'opaque')) c.put(req, r.clone());
      return r;
    })());
    return;
  }
  if (url.origin !== self.location.origin) return;
  e.respondWith((async () => {
    const c = await caches.open(PAGES);
    const page = req.mode === 'navigate' || url.pathname.endsWith('/') || url.pathname.endsWith('.html');
    const key = page ? 'index.html' : req;
    const net = fetch(req).then(r => { if (r && r.ok) c.put(key, r.clone()); return r; });
    if (page) {
      try { return await withTimeout(net, 3000); }
      catch (err) { const hit = await c.match('index.html'); if (hit) return hit; return net; }
    }
    const hit = await c.match(req);
    if (hit) { net.catch(() => {}); return hit; }
    return net;
  })());
});
