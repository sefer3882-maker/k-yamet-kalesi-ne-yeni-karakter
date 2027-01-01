// Kıyamet Kalesi: internetsiz oynama.
// İnternet varsa hep en yeni sürüm gelir, yoksa son açılan sürüm çalışır.
const AD = 'kiyamet-kalesi-1';
const DOSYA = ['./', 'manifest.webmanifest', 'simge-180.png', 'simge-192.png', 'simge-512.png', 'simge-maske-512.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(AD).then(c => c.addAll(DOSYA)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(L => Promise.all(L.filter(k => k.startsWith('kiyamet-kalesi-') && k !== AD).map(k => caches.delete(k)))).then(() => self.clients.claim())));
const sakla = (istek, y) => { if (y.ok || y.type === 'opaque') { const k = y.clone(); caches.open(AD).then(c => c.put(istek, k)); } return y; };
self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url);
  if (q.method !== 'GET') return;
  const yaziTipi = /^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if (u.origin !== location.origin && !yaziTipi) return;
  if (yaziTipi) { e.respondWith(caches.match(q).then(v => v || fetch(q).then(y => sakla(q, y)))); return; }
  const anahtar = q.mode === 'navigate' ? './' : q;
  const ag = fetch(q).then(y => sakla(anahtar, y));
  // zayıf internette 4 saniyeden fazla bekletme
  const bekle = new Promise((_, red) => setTimeout(red, 4000));
  e.respondWith(Promise.race([ag, bekle]).catch(() => caches.match(anahtar).then(v => v || ag)));
  e.waitUntil(ag.catch(() => {}));
});
