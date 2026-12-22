const APP_CACHE = 'rijal-ul-hadith-v9';
const RUNTIME_CACHE = 'rijal-runtime-v9';

const SHELL_ASSETS = [
  './',
  './index.html',
  './rijal.html',
  './help.html',
  './vid.html',
  './icon.png',
  './icon-192.png',
  './icon-512.png',
  './icon-maskable-512.png',
  './manifest.webmanifest',
  './manifest-rijal.webmanifest',
  './scopes.json',
  './fatawa.js',
  './eng_ur_db.js'
];

const CDN_PRECACHE = [
  'https://cdn.tailwindcss.com/3.4.17',
  'https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js',
  'https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js'
];

const CACHEABLE_HOSTS = new Set([
  'cdn.tailwindcss.com',
  'cdn.jsdelivr.net',
  'unpkg.com',
  'fonts.googleapis.com',
  'fonts.gstatic.com'
]);

const PAGE_FILES = new Set(['', 'index.html', 'rijal.html', 'help.html', 'vid.html']);

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const appCache = await caches.open(APP_CACHE);
    await Promise.allSettled(
      SHELL_ASSETS.map(url => appCache.add(new Request(url, { cache: 'reload' })))
    );
    const runtimeCache = await caches.open(RUNTIME_CACHE);
    await Promise.allSettled(
      CDN_PRECACHE.map(async url => {
        try {
          const res = await fetch(new Request(url, { mode: 'cors' }));
          if (res && (res.ok || res.type === 'opaque')) {
            await runtimeCache.put(url, res);
          }
        } catch (err) {
          try {
            const opaqueRes = await fetch(new Request(url, { mode: 'no-cors' }));
            if (opaqueRes && opaqueRes.type === 'opaque') {
              await runtimeCache.put(url, opaqueRes);
            }
          } catch (_) {}
        }
      })
    );
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(
      keys
        .filter(k => k !== APP_CACHE && k !== RUNTIME_CACHE)
        .map(k => caches.delete(k))
    );
    await self.clients.claim();
  })());
});

function isSkippableLocal(pathname) {
  if (pathname.includes('/books/')) return true;
  if (pathname.includes('/rijal_ar/') && pathname.endsWith('.json.gz')) return true;
  if (/\.(am|xlsx|zip)$/i.test(pathname)) return true;
  return false;
}

async function networkFirstPage(request, pageFile) {
  const cache = await caches.open(APP_CACHE);
  try {
    const res = await fetch(request);
    if (res && res.ok) {
      cache.put(request, res.clone()).catch(() => {});
    }
    return res;
  } catch (_) {
    const exact = await cache.match(request, { ignoreSearch: true });
    if (exact) return exact;
    if (pageFile === 'rijal.html') {
      const rijal = await cache.match('./rijal.html');
      if (rijal) return rijal;
    }
    const home = await cache.match('./index.html');
    if (home) return home;
    return new Response('Offline — please reconnect once to finish caching.', {
      status: 503,
      headers: { 'Content-Type': 'text/plain; charset=utf-8' }
    });
  }
}

async function staleWhileRevalidate(request, cacheName) {
  const cache = await caches.open(cacheName);
  const cached = await cache.match(request);
  const fetchPromise = fetch(request)
    .then(res => {
      if (res && (res.ok || res.type === 'opaque')) {
        cache.put(request, res.clone()).catch(() => {});
      }
      return res;
    })
    .catch(() => null);
  if (cached) return cached;
  const net = await fetchPromise;
  if (net) return net;
  return new Response('', { status: 504 });
}

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  let url;
  try {
    url = new URL(e.request.url);
  } catch (_) {
    return;
  }

  if (url.origin !== self.location.origin) {
    if (CACHEABLE_HOSTS.has(url.hostname)) {
      e.respondWith(staleWhileRevalidate(e.request, RUNTIME_CACHE));
    }
    return;
  }

  if (isSkippableLocal(url.pathname)) return;

  const pageFile = url.pathname.split('/').pop() || '';
  const isPage = e.request.mode === 'navigate' || PAGE_FILES.has(pageFile);

  if (isPage) {
    e.respondWith(networkFirstPage(e.request, pageFile));
    return;
  }

  e.respondWith(staleWhileRevalidate(e.request, RUNTIME_CACHE));
});
