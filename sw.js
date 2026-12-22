const CACHE_NAME = 'rijal-ul-hadith-v7';
const ASSETS = ['./', './index.html', './help.html', './vid.html', './icon.png', './manifest.webmanifest'];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE_NAME)
      .then(c => c.addAll(ASSETS.map(url => new Request(url, { cache: 'reload' }))))
      .catch(() => {})
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin !== self.location.origin) return;

  // Hadith book shards (and the books catalog) are cached — decompressed — in
  // IndexedDB by the app, so let the browser handle them directly instead of
  // storing a second copy in the service-worker cache.
  if (url.pathname.includes('/books/')) return;

  // Network-first for pages and app shell so updates show up immediately,
  // falling back to the cached copy when offline.
  const pageFile = url.pathname.split('/').pop();
  const isPage = e.request.mode === 'navigate' || pageFile === '' || ['index.html', 'help.html', 'vid.html'].includes(pageFile);

  if (isPage) {
    e.respondWith(
      fetch(e.request)
        .then(res => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(CACHE_NAME).then(c => c.put(e.request, copy)).catch(() => {});
          }
          return res;
        })
        .catch(() => caches.match(e.request).then(r => r || caches.match('./index.html')))
    );
    return;
  }

  e.respondWith(
    caches.match(e.request).then(cached => {
      if (cached) return cached;
      return fetch(e.request);
    })
  );
});
