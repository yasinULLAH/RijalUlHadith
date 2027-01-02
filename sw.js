const APP_VERSION = '1798347023';
const PRECACHE_URLS = [
  "apple-touch-icon.png",
  "books/catalog.json",
  "eng_ur_db.js",
  "fatawa.js",
  "favicon.ico",
  "help.html",
  "icon-128.png",
  "icon-144.png",
  "icon-152.png",
  "icon-192.png",
  "icon-384.png",
  "icon-512.png",
  "icon-72.png",
  "icon-96.png",
  "icon-maskable-192.png",
  "icon-maskable-512.png",
  "icon.png",
  "index.html",
  "manifest-rijal.webmanifest",
  "manifest.json",
  "manifest.webmanifest",
  "offline.html",
  "pwa-register.js",
  "rijal.html",
  "rijal_ar/meta.json",
  "scopes.json",
  "vid.html"
];
const CACHE_NAME = 'pwa-cache-' + APP_VERSION;
const RUNTIME_CACHE = 'pwa-runtime-' + APP_VERSION;
const OFFLINE_URL = './offline.html';

const CDN_PRECACHE = [
  'https://cdn.tailwindcss.com/3.4.17',
  'https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js',
  'https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js',
  'https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js'
];

const IMMUTABLE_CDN_HOSTS = new Set([
  'cdn.tailwindcss.com',
  'cdn.jsdelivr.net',
  'unpkg.com',
  'fonts.gstatic.com'
]);

const CACHEABLE_HOSTS = new Set([
  'cdn.tailwindcss.com',
  'cdn.jsdelivr.net',
  'unpkg.com',
  'fonts.googleapis.com',
  'fonts.gstatic.com'
]);

const IDB_ONLY_FILES = new Set([
  'sahih_muslim.json',
  'sahih_muslim_tashkeel.json',
  'sahih_muslim_extra.json.gz'
]);

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    await Promise.all(PRECACHE_URLS.map(async (url) => {
      try {
        const request = new Request(url, { cache: 'reload' });
        const response = await fetch(request);
        if (response && (response.ok || response.type === 'opaque')) {
          await cache.put(new Request(url), response);
        }
      } catch (error) {}
    }));
    const runtime = await caches.open(RUNTIME_CACHE);
    await Promise.allSettled(CDN_PRECACHE.map(async (url) => {
      try {
        const res = await fetch(new Request(url, { mode: 'cors' }));
        if (res && (res.ok || res.type === 'opaque')) {
          await runtime.put(url, res);
        }
      } catch (error) {
        try {
          const opaqueRes = await fetch(new Request(url, { mode: 'no-cors' }));
          if (opaqueRes && opaqueRes.type === 'opaque') {
            await runtime.put(url, opaqueRes);
          }
        } catch (err) {}
      }
    }));
    const indexCached = await cache.match(new Request('index.html'), { ignoreSearch: true });
    if (!indexCached) {
      throw new Error('Critical shell index.html not cached');
    }
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    const hasShell = await cache.match(new Request('index.html'), { ignoreSearch: true });
    if (hasShell) {
      const keys = await caches.keys();
      await Promise.all(keys
        .filter((key) => key !== CACHE_NAME && key !== RUNTIME_CACHE)
        .map((key) => caches.delete(key)));
    }
    await self.clients.claim();
  })());
});

self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') self.skipWaiting();
});

function isSkippableLocal(pathname) {
  const file = pathname.split('/').pop() || '';
  if (file === 'sw.js') return true;
  if (IDB_ONLY_FILES.has(file)) return true;
  if (pathname.includes('/books/') && pathname.endsWith('.json.gz')) return true;
  if (pathname.includes('/rijal_ar/') && pathname.endsWith('.json.gz')) return true;
  if (/\.(am|xlsx|zip)$/i.test(pathname)) return true;
  return false;
}

async function fetchWithTimeout(request, ms) {
  if (typeof AbortController !== 'function') return fetch(request);
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), ms);
  try {
    return await fetch(request, { signal: ctrl.signal });
  } finally {
    clearTimeout(timer);
  }
}

async function offlineFallback() {
  const cache = await caches.open(CACHE_NAME);
  return (await cache.match(OFFLINE_URL)) || Response.error();
}

async function matchPage(cache, request) {
  const direct = await cache.match(request, { ignoreSearch: true });
  if (direct) return direct;
  try {
    const url = new URL(request.url);
    if (url.pathname.endsWith('/')) {
      const indexUrl = url.origin + url.pathname + 'index.html';
      return (await cache.match(indexUrl, { ignoreSearch: true })) || null;
    }
    if (url.pathname.endsWith('/rijal.html')) {
      return (await cache.match('./rijal.html', { ignoreSearch: true })) || null;
    }
  } catch (error) {}
  return null;
}

async function cacheFirstExternal(request) {
  const cache = await caches.open(RUNTIME_CACHE);
  const cached = await cache.match(request);
  if (cached) return cached;
  try {
    const res = await fetch(request);
    if (res && (res.ok || res.type === 'opaque')) {
      cache.put(request, res.clone()).catch(() => {});
    }
    return res;
  } catch (error) {
    return new Response('', { status: 504 });
  }
}

async function swrExternal(request) {
  const cache = await caches.open(RUNTIME_CACHE);
  const cached = await cache.match(request);
  const net = fetch(request).then((res) => {
    if (res && (res.ok || res.type === 'opaque')) {
      cache.put(request, res.clone()).catch(() => {});
    }
    return res;
  }).catch(() => null);
  if (cached) return cached;
  const fresh = await net;
  if (fresh) return fresh;
  return new Response('', { status: 504 });
}

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;

  let url;
  try {
    url = new URL(request.url);
  } catch (error) {
    return;
  }

  if (url.origin !== self.location.origin) {
    if (IMMUTABLE_CDN_HOSTS.has(url.hostname)) {
      event.respondWith(cacheFirstExternal(request));
    } else if (CACHEABLE_HOSTS.has(url.hostname)) {
      event.respondWith(swrExternal(request));
    }
    return;
  }

  if (isSkippableLocal(url.pathname)) return;

  if (request.mode === 'navigate') {
    event.respondWith((async () => {
      const cache = await caches.open(CACHE_NAME);
      const cached = await matchPage(cache, request);
      const refresh = fetchWithTimeout(request, 4500).then((response) => {
        if (response && response.ok) {
          cache.put(request, response.clone()).catch(() => {});
        }
        return response;
      }).catch(() => null);
      if (cached) {
        event.waitUntil(refresh);
        return cached;
      }
      const response = await refresh;
      if (response && response.ok) return response;
      const scopeIndex = new URL('index.html', self.registration.scope).toString();
      return (await cache.match(scopeIndex, { ignoreSearch: true }))
        || (await offlineFallback());
    })());
    return;
  }

  event.respondWith((async () => {
    const cache = await caches.open(CACHE_NAME);
    const cached = await cache.match(request, { ignoreSearch: true });
    if (cached) {
      fetch(request).then((response) => {
        if (response && response.ok) cache.put(request, response.clone()).catch(() => {});
      }).catch(() => {});
      return cached;
    }
    try {
      const response = await fetch(request);
      if (response && response.ok) cache.put(request, response.clone()).catch(() => {});
      return response;
    } catch (error) {
      return new Response('', { status: 504 });
    }
  })());
});
