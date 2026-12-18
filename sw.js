const V = 'hl-v23';
const FILES = ['./','index.html','manifest.webmanifest','logo.svg','hero.svg','cover.svg','still1.svg','still2.svg','still3.svg','still4.svg','still5.svg','design-en.svg','design-ar.svg'].concat(Array.from({length:24},(_,i)=>'gal/g'+('0'+(i+1)).slice(-2)+'.jpg'));
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(V).then(ch => ch.put(e.request, c)); return r; }).catch(() => caches.match(e.request).then(m => m || caches.match('index.html'))));
});
