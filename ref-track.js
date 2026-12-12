/* =============================================================================
   ref-track.js — 추천인(?ref=) 영구 추적 · 2026-12-07
   ─────────────────────────────────────────────────────────────────────────────
   1) 주소에 ?ref=구현철_5875 가 있으면
        localStorage(kroadblock_ref, kroadblock_ref_ts) + 쿠키(kroadblock_ref, 90일)에 저장
   2) 며칠 뒤 ?ref= 없이 chadan.co.kr 로 다시 들어와도 90일 안이면 저장값을 그대로 쓴다.
      (URL에 새 ?ref=가 명시적으로 오면 그 값으로 갱신, 빈 값이면 기존 값 유지)
   3) 숨은 입력 #refField / input[name=ref] 를 저장값으로 채운다(폼 전송에 실림)
   4) 같은 사이트 안의 페이지 이동 링크(index·free·partner·simple·dispatch·proto-docs·proto-full)에
      ?ref= 를 자동으로 붙여 준다.
   5) 카톡 상담 링크(pf.kakao.com…)를 누르면 [추천: 코드] 를 클립보드에 복사하고
      2.5초 토스트로 안내한다(새 탭 이동은 그대로 진행 — 막지 않는다).
   ※ 기존 디자인·색상·레이아웃은 건드리지 않는다. 토스트만 자체 스타일(화면 하단 고정).
   ========================================================================== */
(function () {
  "use strict";

  var LS = "kroadblock_ref";
  var LST = "kroadblock_ref_ts";
  var CK = "kroadblock_ref";
  var LEGACY = "qReferrer";           /* 2026-12-04 이전 폰클릭 기록 코드와 호환 */
  var DAY_MS = 24 * 60 * 60 * 1000;
  var TERM_DAYS = 90;
  var MAXAGE = TERM_DAYS * 24 * 60 * 60;
  var PAGES = /^\/(?:|index\.html|free\.html|partner\.html|simple\.html|dispatch\.html|proto-docs\.html|proto-full\.html)$/i;
  /* 2026-12-11 지역·작업 전용 페이지(/jeonju/ · /tunnel/ …)도 추천인을 이어받는다 */
  var REGION = /^\/(?:jeonju|iksan|yeosu|suncheon|mokpo|seoul|daejeon|busan|tunnel)\/(?:index\.html)?$/i;
  var REGION_HOME = /^\/(?:jeonju|iksan|yeosu|suncheon|mokpo|seoul|daejeon|busan|tunnel)$/i;

  function norm(v) {
    return String(v == null ? "" : v).replace(/\s+/g, " ").trim().slice(0, 40);
  }
  function lsGet(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function ckGet() {
    try {
      var parts = String(document.cookie || "").split(";");
      for (var i = 0; i < parts.length; i++) {
        var p = parts[i].replace(/^\s+/, "");
        if (p.slice(0, CK.length + 1) === CK + "=") {
          var raw = p.slice(CK.length + 1);
          try { return norm(decodeURIComponent(raw)); } catch (e1) { return norm(raw); }
        }
      }
    } catch (e) {}
    return "";
  }
  function ckSet(v) {
    try {
      var c = CK + "=" + encodeURIComponent(v) + "; path=/; max-age=" + MAXAGE + "; SameSite=Lax";
      if (location.protocol === "https:") { c += "; Secure"; }
      document.cookie = c;
    } catch (e) {}
  }
  function fromUrl() {
    try { return norm(new URLSearchParams(location.search || "").get("ref")); } catch (e) { return ""; }
  }
  function saved() {
    var v = norm(lsGet(LS));
    var ts = Number(lsGet(LST) || 0) || 0;
    if (v) {
      if (ts && (Date.now() - ts) > (TERM_DAYS * DAY_MS)) { return ""; }   /* 90일 지났으면 버린다 */
      return v;
    }
    return ckGet();                                                        /* 쿠키(수명 90일)로 대체 */
  }
  function persist(v) {
    lsSet(LS, v);
    lsSet(LST, String(Date.now()));
    lsSet(LEGACY, v);                                                      /* 옛 전화클릭 기록 코드도 이어서 사용 */
    ckSet(v);
  }

  var ref = "";
  try {
    var q = fromUrl();
    if (q) { ref = q; persist(q); }                                        /* URL에 새 추천인이 왔을 때만 갱신 */
    else {
      ref = saved();
      if (ref) { lsSet(LEGACY, ref); }
    }
  } catch (e) { ref = ""; }

  function refName(c) {
    return norm(c).replace(/_[0-9]{4}(_[0-9]+)?$/, "");
  }

  /* 같은 사이트의 폼·랜딩 페이지 링크에만 ?ref= 를 붙인다 */
  function withRef(href) {
    if (!ref) { return href; }
    try {
      var u = new URL(href, location.href);
      if (u.origin !== location.origin) { return href; }
      if (!PAGES.test(u.pathname) && !REGION.test(u.pathname) && !REGION_HOME.test(u.pathname)) { return href; }
      var cur = "";
      try { cur = norm(u.searchParams.get("ref")); } catch (e0) {}
      if (cur) { return href; }
      u.searchParams.set("ref", ref);
      return u.pathname + u.search + u.hash;
    } catch (e) { return href; }
  }

  /* 팀 귀속 코드 — ?branch=가 우선, 없으면 추천 링크(?ref= · 저장된 추천인)를 그대로 이어받는다 (2026-12-12).
     · 이 코드로 들어와 파트너 등록하면 그 사람의 산하 팀원으로 자동 귀속된다(partner_register 의 branch). */
  function branchCode() {
    var b = "";
    try { b = norm(new URLSearchParams(location.search || "").get("branch")); } catch (e) { b = ""; }
    if (b) { return b; }
    return ref || "";
  }
  function branchFrom() {
    var b = "";
    try { b = norm(new URLSearchParams(location.search || "").get("branch")); } catch (e) { b = ""; }
    if (b) { return "branch"; }
    return ref ? "ref" : "";
  }

  window.KRB_REF = ref;
  window.KRB = {
    get: function () { return ref; },
    name: refName,
    days: TERM_DAYS,
    link: withRef,
    teamCode: branchCode,
    teamFrom: branchFrom,
    save: function (v) { var x = norm(v); if (x) { ref = x; persist(x); } return ref; }
  };

  /* ───────── 토스트 (자체 스타일, 2.5초) ───────── */
  function toast(msg) {
    try {
      var el = document.getElementById("krbRefToast");
      if (!el) {
        el = document.createElement("div");
        el.id = "krbRefToast";
        el.setAttribute("role", "status");
        el.setAttribute("aria-live", "polite");
        el.style.cssText =
          "position:fixed;left:50%;bottom:24px;z-index:2147483000;max-width:88vw;" +
          "transform:translate(-50%,14px);padding:11px 16px;border-radius:12px;" +
          "background:rgba(15,23,42,.97);color:#e8eef7;border:1px solid rgba(148,163,184,.35);" +
          "box-shadow:0 14px 34px rgba(0,0,0,.45);text-align:center;letter-spacing:-.02em;" +
          "font:800 13px/1.45 'Pretendard','Apple SD Gothic Neo','Malgun Gothic',system-ui,sans-serif;" +
          "opacity:0;pointer-events:none;transition:opacity .18s,transform .18s";
        document.body.appendChild(el);
      }
      el.textContent = msg;
      el.style.opacity = "1";
      el.style.transform = "translate(-50%,0)";
      if (el._t) { clearTimeout(el._t); }
      el._t = setTimeout(function () {
        el.style.opacity = "0";
        el.style.transform = "translate(-50%,14px)";
      }, 2500);
    } catch (e) {}
  }

  function legacyCopy(t) {
    try {
      var ta = document.createElement("textarea");
      ta.value = t;
      ta.setAttribute("readonly", "");
      ta.style.cssText = "position:fixed;top:0;left:-9999px;opacity:0";
      document.body.appendChild(ta);
      ta.select();
      try { ta.setSelectionRange(0, t.length); } catch (e1) {}
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (e2) { ok = false; }
      document.body.removeChild(ta);
      return ok;
    } catch (e) { return false; }
  }
  function copyText(t) {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        return navigator.clipboard.writeText(t)["catch"](function () { legacyCopy(t); });
      }
    } catch (e) {}
    legacyCopy(t);
  }

  function fillFields() {
    try {
      var els = document.querySelectorAll("#refField, input[name='ref']");
      for (var i = 0; i < els.length; i++) {
        var el = els[i];
        if (el && el.tagName === "INPUT" && !String(el.value || "").trim() && ref) { el.value = ref; }
      }
    } catch (e) {}
  }
  function rewriteLinks() {
    if (!ref) { return; }
    try {
      var as = document.querySelectorAll("a[href]");
      for (var i = 0; i < as.length; i++) {
        var a = as[i];
        var href = a.getAttribute("href");
        if (!href || href.charAt(0) === "#") { continue; }
        if (/^(tel:|mailto:|javascript:|sms:|https?:\/\/(?!chadan\.co\.kr|www\.chadan\.co\.kr))/i.test(href)) { continue; }
        var next = withRef(href);
        if (next !== href) { a.setAttribute("href", next); }
      }
    } catch (e) {}
  }
  function bindKakao() {
    if (!ref) { return; }
    try {
      document.addEventListener("click", function (ev) {
        var t = ev.target;
        var a = (t && t.closest) ? t.closest('a[href*="pf.kakao.com"]') : null;
        if (!a) { return; }
        copyText("[추천: " + ref + "]");
        toast("추천코드가 복사됐어요 · 카톡 채팅창에 붙여넣어 주세요");
      }, true);
    } catch (e) {}
  }

  function boot() {
    fillFields();
    rewriteLinks();
    bindKakao();
    /* 폼이 늦게 그려지는 페이지(모달 등) 대비 한 번 더 */
    setTimeout(fillFields, 1200);
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }

  /* 관리자·개발 확인용 (콘솔) */
  try {
    if (/[?&]refdebug=1/.test(location.search || "") && window.console) {
      console.log("[KRB] ref =", ref, "| 저장값 =", saved(), "| 쿠키 =", ckGet());
    }
  } catch (e) {}
})();
