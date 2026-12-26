const CACHE = 'rumbo-offline-v1.1';
const ROOT = new URL('./', self.location.href).href;
const ASSETS = ['index.html','manifest.webmanifest','icon-192.png','icon-512.png'].map(x => new URL(x, ROOT).href);
self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k=>k.startsWith('rumbo-offline-') && k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
self.addEventListener('fetch', event => {
  const url = new URL(event.request.url);
  if (event.request.method!=='GET'||url.origin!==self.location.origin) return;
  if(event.request.mode==='navigate' && (url.href===ROOT || url.href===ASSETS[0])) {
    event.respondWith(caches.open(CACHE).then(cache=>cache.match(ASSETS[0])).then(hit=>hit||fetch(event.request)));
  } else if(ASSETS.includes(url.href)) {
    event.respondWith(caches.open(CACHE).then(cache=>cache.match(event.request)).then(hit=>hit||fetch(event.request)));
  }
});
