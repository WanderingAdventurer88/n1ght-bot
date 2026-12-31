// N1GHT Bot dashboard – service worker len pre PWA inštaláciu.
// Network-first: dashboard aj API idú vždy zo siete (žiadne staré dáta
// ani uložené heslá v cache), offline sa ukáže len krátka hláška.
self.addEventListener('install', event => self.skipWaiting());
self.addEventListener('activate', event => event.waitUntil(clients.claim()));
self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;
  event.respondWith(
    fetch(event.request).catch(() => new Response(
      '<!doctype html><html lang="sk"><meta charset="utf-8">' +
      '<body style="background:#0a0a0c;color:#f2f2f5;font-family:system-ui;' +
      'text-align:center;padding:60px 20px"><h1>N1GHT Bot</h1>' +
      '<p>Server momentálne neodpovedá. Skús znova o chvíľu.</p></body></html>',
      { headers: { 'Content-Type': 'text/html; charset=utf-8' } }
    ))
  );
});
