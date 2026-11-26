// Site Schedule service worker: lets the app install and open without signal.
// Network first for everything (so updates show straight away); the last copy is used when offline.
// Job data (/api/) is never cached here; the app keeps its own offline copy.
const CACHE = "site-schedule-v1";
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== "GET" || u.origin !== location.origin || u.pathname.includes("/api/")) return;
  e.respondWith(
    fetch(r).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(r, copy)); }
      return res;
    }).catch(() => caches.match(r).then(m => m || caches.match(new URL("./", self.registration.scope).href)))
  );
});
