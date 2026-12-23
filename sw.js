// Eski reklama service worker'i olib tashlandi (2026-12-22). Bu fayl mehmonlardagi eskisini bekor qiladi.
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.registration.unregister()); });
