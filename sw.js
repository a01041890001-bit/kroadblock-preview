/* 전국 도로차단 서비스 — 최소 서비스 워커 (2026-12-11)
   · 홈 화면 추가(앱 설치) 조건 충족용. 캐시는 하지 않고 모든 요청을 네트워크로 그대로 통과시킵니다.
   · 그래서 배치도·공무팀 서류·관리자(admin.html)처럼 수시로 바뀌는 화면이 옛 파일로 남지 않습니다.
   · 새 sw.js 가 내려오면 바로 교체(skipWaiting)됩니다. */
"use strict";

self.addEventListener("install", function () {
  self.skipWaiting();
});

self.addEventListener("activate", function (event) {
  event.waitUntil(self.clients.claim());
});

/* 캐시 없이 네트워크 그대로 통과 — 저장(캐시)하는 파일이 하나도 없습니다. */
self.addEventListener("fetch", function (event) {
  if (event.request.method !== "GET") { return; }
  event.respondWith(fetch(event.request));
});
