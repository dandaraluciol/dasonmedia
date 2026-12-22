/* DASON 2027: comportamento do site, sem bibliotecas. Fonte: _build/site.js
   Linguagem de movimento: ponto, linha, estrutura. Tudo respeita "reduzir movimento" e funciona sem cursor. */
(function () {
  "use strict";
  window.__dason = 1;
  var d = document, H = d.documentElement, W = window;
  var mm = function (q) { return W.matchMedia && matchMedia(q).matches; };
  var RM = mm("(prefers-reduced-motion: reduce)"), FINE = mm("(hover: hover) and (pointer: fine)");
  var CFG = W.DASON_CFG || {};
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function get(st, k) { try { return W[st].getItem(k); } catch (e) { return null; } }
  function put(st, k, v) { try { v === null ? W[st].removeItem(k) : W[st].setItem(k, v); } catch (e) {} }
  var TXT = {}; try { TXT = JSON.parse($("#txt").textContent); } catch (e) {}
  var PAGE = d.body.getAttribute("data-page") || "";
  function clamp(v, a, b) { return Math.min(b, Math.max(a, v)); }

  /* ---------- consentimento e medição: nada opcional carrega antes do "sim" ---------- */
  var CK = "dason-consent", CV = 1, consent = null;
  try { consent = JSON.parse(get("localStorage", CK) || "null"); if (consent && (consent.v !== CV || Date.now() - consent.t > 180 * 864e5)) consent = null; } catch (e) {}
  var gaOn = false;
  function loadGA() {
    if (gaOn || !CFG.ga4 || !consent || !consent.a) return;
    gaOn = true; W["ga-disable-" + CFG.ga4] = false;
    W.dataLayer = W.dataLayer || []; W.gtag = function () { W.dataLayer.push(arguments); };
    gtag("js", new Date());
    gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "granted" });
    gtag("config", CFG.ga4, { allow_google_signals: false, allow_ad_personalization_signals: false, cookie_expires: 34128000 });
    if (CFG.preview) return;
    var s = d.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(CFG.ga4); d.head.appendChild(s);
  }
  function track(n, p) { if (gaOn && consent && consent.a && W.gtag) gtag("event", n, p || {}); }
  W.DASON_TRACK = track;
  function saveConsent(a) {
    var had = consent && consent.a;
    consent = { v: CV, a: !!a, t: Date.now() }; put("localStorage", CK, JSON.stringify(consent));
    if (a) { loadGA(); saveOrigin(); }
    else {
      if (CFG.ga4) W["ga-disable-" + CFG.ga4] = true;
      put("sessionStorage", "dason-utm", null);
      if (had) d.cookie.split(";").forEach(function (c) { var n = c.split("=")[0].trim(); if (/^_ga/.test(n)) ["", ";domain=" + location.hostname, ";domain=." + location.hostname].forEach(function (x) { d.cookie = n + "=;path=/;max-age=0" + x; }); });
      gaOn = false;
    }
  }
  var box = $("#ck"), ckBack = null;
  function ckShow(level2) {
    if (!box) return; ckBack = d.activeElement;
    $(".l1", box).hidden = !!level2; $(".l2", box).hidden = !level2;
    $("#ck-a").checked = !!(consent && consent.a);
    box.hidden = false; if (level2) $("h2", $(".l2", box)).focus();
  }
  function ckHide() { box.hidden = true; if (ckBack && ckBack.focus && ckBack !== d.body) ckBack.focus({ preventScroll: true }); }
  if (box) {
    box.addEventListener("click", function (e) {
      var b = e.target.closest("[data-ck]"); if (!b) return;
      var k = b.getAttribute("data-ck");
      if (k === "all") { saveConsent(true); ckHide(); } else if (k === "none") { saveConsent(false); ckHide(); }
      else if (k === "more") ckShow(true); else if (k === "save") { saveConsent($("#ck-a").checked); ckHide(); }
    });
    $$("[data-ck-open]").forEach(function (b) { b.addEventListener("click", function () { ckShow(true); }); });
    if (CFG.ga4 && !consent) setTimeout(function () { if (!consent && box.hidden) ckShow(false); }, H.classList.contains("intro-on") ? 3200 : 900);
  }
  function origin() {
    var q = new URLSearchParams(location.search), o = [];
    ["utm_source", "utm_medium", "utm_campaign", "ref"].forEach(function (k) { var v = q.get(k); if (v) o.push(k + "=" + v.slice(0, 60)); });
    return o.join(" | ");
  }
  function saveOrigin() { var o = origin(); if (o) put("sessionStorage", "dason-utm", o); }
  if (consent && consent.a) { loadGA(); saveOrigin(); }
  d.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a,button"); if (!a) return;
    var h = a.getAttribute("href") || "";
    if (/^mailto:/.test(h)) track("email_click", { page: PAGE });
    else if (a.hasAttribute("data-cta")) track("cta_click", { cta: a.getAttribute("data-cta"), page: PAGE });
    else if (/instagram\.com|tiktok\.com/.test(h)) track("social_click", { network: /tiktok/.test(h) ? "tiktok" : "instagram" });
    else if (a.hasAttribute("data-svc")) track("service_interest", { service: a.getAttribute("data-svc") });
  });

  /* ---------- abertura: qualquer gesto encerra ---------- */
  if (H.classList.contains("intro-on")) {
    var endI = function () { H.classList.add("intro-skip"); ["pointerdown", "keydown", "wheel", "touchmove"].forEach(function (n) { W.removeEventListener(n, endI); }); };
    ["pointerdown", "keydown", "wheel", "touchmove"].forEach(function (n) { W.addEventListener(n, endI, { passive: true }); });
    setTimeout(endI, 3000);
  }

  /* ---------- cabeçalho, menus ---------- */
  var hd = $(".hd"), zones = $$("[data-th]"), mb = $(".mb"), mn = $(".mnav");
  function setMenu(o) {
    mn.classList.toggle("open", o); mb.setAttribute("aria-expanded", String(o)); mb.setAttribute("aria-label", mb.getAttribute(o ? "data-c" : "data-o"));
    d.body.style.overflow = o ? "hidden" : ""; mn.inert = !o; upd();
    if (!o) mb.focus({ preventScroll: true });
  }
  if (mb) {
    mn.inert = true;
    mb.addEventListener("click", function () { setMenu(!mn.classList.contains("open")); });
    d.addEventListener("keydown", function (e) { if (e.key === "Escape" && mn.classList.contains("open")) setMenu(false); });
    W.addEventListener("resize", function () { if (innerWidth > 1080 && mn.classList.contains("open")) setMenu(false); });
    $$("a", mn).forEach(function (a) { a.addEventListener("click", function () { d.body.style.overflow = ""; }); });
  }
  var dd = $(".dd"), db = $(".dd-b");
  if (dd) {
    var dt, op = function (o) { clearTimeout(dt); db.setAttribute("aria-expanded", String(o)); req(); };
    db.addEventListener("click", function (e) { if (FINE && e.detail) { op(true); return; } op(db.getAttribute("aria-expanded") !== "true"); });
    if (FINE) { dd.addEventListener("mouseenter", function () { op(true); }); dd.addEventListener("mouseleave", function () { dt = setTimeout(function () { op(false); }, 160); }); }
    dd.addEventListener("focusout", function (e) { if (!dd.contains(e.relatedTarget)) op(false); });
    d.addEventListener("keydown", function (e) { if (e.key === "Escape" && db.getAttribute("aria-expanded") === "true") { op(false); if (dd.contains(d.activeElement)) db.focus(); } });
  }

  /* ---------- tudo que depende da rolagem: um só quadro ---------- */
  var hero = $(".hero"), orb = $(".orb"), stack = $(".stack"), steps = $(".steps"), sli = steps ? $$("li", steps) : [], top = $(".top"), bar = $(".bar"), fin = $(".fin"), mob = $$(".shot .mob"), ctas = $$("main .btn.mag"), tk = false;
  function upd() {
    tk = false;
    var y = W.scrollY, vh = innerHeight, dark = false, i, r;
    for (i = 0; i < zones.length; i++) { r = zones[i].getBoundingClientRect(); if (r.top <= 36 && r.bottom > 36) dark = zones[i].getAttribute("data-th") === "d"; }
    if (hero && !RM) {
      var p = clamp(y / (hero.offsetHeight - vh), 0, 1), e = p * p * (3 - 2 * p);
      orb.style.setProperty("--os", (1 + e * (innerWidth < 821 ? 3.4 : 2.7)).toFixed(3));
      stack.style.setProperty("--ex", p.toFixed(3));
      if (y < hero.offsetHeight - 40) dark = p > .62;
    }
    if (mn && mn.classList.contains("open")) dark = true;
    if (hd) { hd.classList.toggle("on-dark", dark); var inH = (hero && !RM && y < hero.offsetHeight - vh * .9) || (PAGE === "contact" && innerWidth > 820), mo = mn && mn.classList.contains("open"); hd.classList.toggle("blend", !!inH && !mo && !(db && db.getAttribute("aria-expanded") === "true")); hd.classList.toggle("solid", y > 24 && !inH && !mo); }
    if (steps) { r = steps.getBoundingClientRect(); var q = clamp((vh * .62 - r.top) / r.height, 0, 1); if (RM) q = 1; steps.style.setProperty("--p", q.toFixed(3)); sli.forEach(function (l) { l.classList.toggle("on", RM || l.getBoundingClientRect().top < vh * .62); }); }
    if (fin && !RM) { r = fin.getBoundingClientRect(); fin.style.setProperty("--fp", clamp((vh - r.top) / vh, 0, 1).toFixed(3)); }
    if (!RM) mob.forEach(function (m) { r = m.parentNode.getBoundingClientRect(); if (r.bottom > 0 && r.top < vh) m.style.setProperty("--py", ((r.top + r.height / 2 - vh / 2) / vh * -46).toFixed(1) + "px"); });
    if (top) top.classList.toggle("on", y > vh * 1.6);
    if (bar) { var ft = $(".ft"), fr = ft ? ft.getBoundingClientRect().top : 9e9; var see = ctas.some(function (c) { var q = c.getBoundingClientRect(); return q.width && q.bottom > 70 && q.top < vh; }), bo = y > vh * .75 && fr > vh * .8 && !see; bar.classList.toggle("on", bo); d.body.classList.toggle("bar-on", bo && innerWidth < 821); }
  }
  function req() { if (!tk) { tk = true; requestAnimationFrame(upd); } }
  W.addEventListener("scroll", req, { passive: true }); W.addEventListener("resize", req); upd();
  if (top) top.addEventListener("click", function () { W.scrollTo({ top: 0, behavior: RM ? "auto" : "smooth" }); });

  /* ---------- revelação: títulos por palavra e blocos ---------- */
  if (!RM && "IntersectionObserver" in W) {
    $$(".ln").forEach(function (h) {
      var n = { i: 0 };
      (function sp(el) {
        Array.prototype.slice.call(el.childNodes).forEach(function (c) {
          if (c.nodeType === 3) {
            var f = d.createDocumentFragment();
            c.textContent.split(/(\s+)/).forEach(function (t) {
              if (!t) return; if (/^\s+$/.test(t)) { f.appendChild(d.createTextNode(" ")); return; }
              var a = d.createElement("span"), b = d.createElement("span"); a.className = "wd"; b.textContent = t; b.style.setProperty("--i", n.i++); a.appendChild(b); f.appendChild(a);
            });
            el.replaceChild(f, c);
          } else if (c.nodeType === 1 && c.tagName !== "BR") sp(c);
        });
      })(h);
    });
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: .1, rootMargin: "0px 0px -5% 0px" });
    $$(".rv,.ln").forEach(function (el) { io.observe(el); });
    W.addEventListener("beforeprint", function () { $$(".rv,.ln").forEach(function (el) { el.classList.add("in"); }); });
  } else $$(".rv,.ln").forEach(function (el) { el.classList.add("in"); });

  /* ---------- cursor: inclinação, ímã, luz e anel (só com mouse) ---------- */
  if (stack) {
    var lay = $$(".layers button"), pls = $$(".pl", stack);
    var pick = function (i) { stack.classList.toggle("pick", i >= 0); pls.forEach(function (p, k) { p.classList.toggle("on", k === i); }); lay.forEach(function (b) { b.setAttribute("aria-pressed", String(+b.getAttribute("data-k") === i)); }); };
    lay.forEach(function (b) { var k = +b.getAttribute("data-k"); b.addEventListener("click", function () { pick(b.getAttribute("aria-pressed") === "true" ? -1 : k); }); if (FINE) { b.addEventListener("mouseenter", function () { pick(k); }); b.addEventListener("mouseleave", function () { pick(-1); }); } });
    if (!FINE) pls.forEach(function (p, k) { p.addEventListener("click", function () { pick(p.classList.contains("on") ? -1 : k); }); });
    if (!RM) {
      var tx = 0, ty = 0, cx = 0, cy = 0, live = true, t0 = performance.now(), ptr = 0;
      if (FINE) W.addEventListener("pointermove", function (e) { tx = (e.clientX / innerWidth - .5) * 24; ty = (e.clientY / innerHeight - .5) * -14; ptr = 1; }, { passive: true });
      new IntersectionObserver(function (es) { var v = es[0].isIntersecting; if (v && !live) { live = true; requestAnimationFrame(loop); } live = v; }).observe($(".hero-s"));
      var loop = function (t) {
        if (!live) return;
        var s = (t - t0) / 1000, ax = ptr ? tx : Math.sin(s * .5) * 7, ay = ptr ? ty : Math.cos(s * .4) * 3;
        cx += (ax - cx) * .06; cy += (ay - cy) * .06;
        stack.style.setProperty("--rx", cx.toFixed(2)); stack.style.setProperty("--ry", cy.toFixed(2)); requestAnimationFrame(loop);
      };
      requestAnimationFrame(loop);
    }
  }
  if (FINE && !RM) {
    $$(".shot").forEach(function (s) {
      s.addEventListener("pointermove", function (e) { var r = s.getBoundingClientRect(); s.style.setProperty("--tx", ((e.clientX - r.left) / r.width - .5) * 7 + "deg"); s.style.setProperty("--ty", ((e.clientY - r.top) / r.height - .5) * -5 + "deg"); });
      s.addEventListener("pointerleave", function () { s.style.setProperty("--tx", "0deg"); s.style.setProperty("--ty", "0deg"); });
    });
    $$(".btn.mag").forEach(function (b) {
      b.addEventListener("pointermove", function (e) { var r = b.getBoundingClientRect(); b.style.transform = "translate(" + ((e.clientX - r.left - r.width / 2) * .13).toFixed(1) + "px," + ((e.clientY - r.top - r.height / 2) * .22).toFixed(1) + "px)"; });
      b.addEventListener("pointerleave", function () { b.style.transform = ""; });
    });
    $$(".spot").forEach(function (s) { s.parentNode.addEventListener("pointermove", function (e) { var r = s.getBoundingClientRect(); s.style.setProperty("--mx", e.clientX - r.left + "px"); s.style.setProperty("--my", e.clientY - r.top + "px"); }); });
    var cur = d.createElement("div"), lb = d.createElement("span"); cur.className = "cur"; cur.setAttribute("aria-hidden", "true"); cur.appendChild(lb); d.body.appendChild(cur);
    var mx = 0, my = 0, qx = 0, qy = 0, run = false;
    var mv = function () { qx += (mx - qx) * .2; qy += (my - qy) * .2; cur.style.transform = "translate(" + qx.toFixed(1) + "px," + qy.toFixed(1) + "px)"; if (Math.abs(mx - qx) + Math.abs(my - qy) > .2) requestAnimationFrame(mv); else run = false; };
    W.addEventListener("pointermove", function (e) {
      mx = e.clientX; my = e.clientY; if (cur.style.opacity !== "1") { qx = mx; qy = my; }
      var t = e.target.closest ? e.target.closest("[data-cur],a,button,summary,label") : null, big = t && t.getAttribute("data-cur");
      cur.style.opacity = e.target.closest && e.target.closest("input,textarea,select,.dx,.ckb,iframe") ? "0" : "1";
      cur.className = "cur" + (big ? " xl" : (t ? " sm" : "")); if (big) lb.textContent = big;
      if (!run) { run = true; requestAnimationFrame(mv); }
    }, { passive: true });
    H.addEventListener("mouseleave", function () { cur.style.opacity = "0"; });
  }

  /* ---------- abas acessíveis (setas, Home e End) ---------- */
  function tabs(list, on) {
    var bs = $$("[role=tab]", list), ind = $(".ind", list);
    function place() { if (!ind) return; var b = bs.filter(function (x) { return x.getAttribute("aria-selected") === "true"; })[0]; ind.style.width = b.offsetWidth + "px"; ind.style.transform = "translateX(" + b.offsetLeft + "px)"; }
    function sel(i, f) {
      bs.forEach(function (b, k) { b.setAttribute("aria-selected", String(k === i)); b.tabIndex = k === i ? 0 : -1; var p = d.getElementById(b.getAttribute("aria-controls")); if (p) p.hidden = k !== i; });
      place(); if (f) bs[i].focus({ preventScroll: true });
      if (ind) list.scrollTo({ left: bs[i].offsetLeft - 40, behavior: RM ? "auto" : "smooth" });
      if (on) on(i, bs[i]);
    }
    bs.forEach(function (b, i) {
      b.addEventListener("click", function () { sel(i); });
      b.addEventListener("keydown", function (e) { var n = { ArrowRight: i + 1, ArrowDown: i + 1, ArrowLeft: i - 1, ArrowUp: i - 1, Home: 0, End: bs.length - 1 }[e.key]; if (n === undefined) return; e.preventDefault(); sel((n + bs.length) % bs.length, true); });
    });
    if (ind) { place(); W.addEventListener("resize", place); if (d.fonts && d.fonts.ready) d.fonts.ready.then(place); }
    return sel;
  }
  var nt = $(".need-t"), gl = $(".glyph");
  function glyph(s) {
    if (!gl) return; gl.setAttribute("data-s", s);
    $$("circle", gl).forEach(function (c, i) {
      var x, y, k = 1;
      if (s === 0) { x = 120; y = 120; k = i ? 0.01 : 9; }
      else if (s === 1) { x = 12 + i * 27; y = 200 - i * 20 - (i % 2 ? 26 : 0); }
      else { x = 24 + (i % 3) * 96; y = 24 + Math.floor(i / 3) * 96; }
      c.style.transform = "translate(" + x + "px," + y + "px) scale(" + k + ")";
    });
  }
  if (nt) {
    var nsel = tabs(nt, function (i, b) { glyph(i); });
    glyph(0); nt.addEventListener("click", function (e) { var b = e.target.closest("button"); if (b) track("need_selected", { need: b.getAttribute("data-need") }); });
    void nsel;
  }
  $$(".tabs").forEach(function (t) { var s = tabs(t, function (i, b) { var p = d.getElementById(b.getAttribute("aria-controls")); start(p); }); var m = /^#demo-(\w+)/.exec(location.hash); if (m) $$("button", t).forEach(function (b, i) { if (b.getAttribute("aria-controls") === "d-" + m[1]) s(i); }); });

  /* ---------- demonstrações conceituais (dados fictícios) ---------- */
  var D = TXT.demo || {};
  function press(bs, b) { bs.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); }
  $$(".js-site").forEach(function (r) { var w = $(".ws", r), bs = $$("[data-s]", r).filter(function (x) { return x.tagName === "BUTTON"; }); bs.forEach(function (b) { b.addEventListener("click", function () { r.setAttribute("data-u", 1); press(bs, b); w.setAttribute("data-s", b.getAttribute("data-s")); }); });
    r._start = function () { if (RM) return; var k = 0; clearInterval(r._t); r._t = setInterval(function () { if (r.getAttribute("data-u") || k > 1) { clearInterval(r._t); return; } press(bs, bs[++k > 1 ? 1 : k]); w.setAttribute("data-s", k > 1 ? 1 : k); }, 1300); }; });
  $$(".js-chat").forEach(function (r) {
    var log = $(".chat", r), ev = $(".logc ul", r), bs = $$(".chip", r), run = 0;
    function msg(t, me) { var m = d.createElement("div"); m.className = "msg" + (me ? " me" : ""); m.textContent = t; log.appendChild(m); while (log.children.length > 7) log.removeChild(log.firstChild); return m; }
    function play(i, quiet) {
      var s = D.chat[i], my = ++run, t = 0, q = quiet || RM; press(bs, bs[i]); log.textContent = ""; ev.textContent = "";
      function at(ms, f) { if (q) { f(); return; } t += ms; setTimeout(function () { if (my === run) f(); }, t); }
      s.m.forEach(function (m) {
        if (m[0]) at(500, function () { msg(m[1], true); });
        else { var ty; if (!q) at(450, function () { ty = msg("", false); ty.className = "msg ty"; ty.innerHTML = "<i></i><i></i><i></i>"; }); at(850, function () { if (ty) ty.remove(); msg(m[1], false); }); }
        if (m[2]) at(250, function () { var l = d.createElement("li"); l.textContent = m[2]; ev.appendChild(l); });
      });
    }
    bs.forEach(function (b, i) { b.addEventListener("click", function () { r.setAttribute("data-u", 1); play(i); }); });
    play(0, true); r._start = function () { if (!r.getAttribute("data-u")) play(0); };
  });
  $$(".js-crm").forEach(function (r) {
    var cards = $$(".card", r), cols = $$(".col", r), tx = $(".cop p", r), go = $(".cop .btn", r), cur = null;
    function count() { cols.forEach(function (c) { $("h4 span", c).textContent = $$(".card", c).length; }); }
    function sel(c, say) { cur = c; press(cards, c); var i = +c.getAttribute("data-i"), k = cols.indexOf(c.parentNode); tx.innerHTML = ""; var b = d.createElement("b"); b.textContent = D.crm.lead + " "; tx.appendChild(b); tx.appendChild(d.createTextNode(k === 3 ? D.crm.won : D.crm.tips[i][k])); go.hidden = k === 3; void say; }
    cards.forEach(function (c) { c.addEventListener("click", function () { sel(c); }); });
    go.addEventListener("click", function () {
      var k = cols.indexOf(cur.parentNode); if (k > 2) return; var a = cur.getBoundingClientRect(); cols[k + 1].appendChild(cur); var z = cur.getBoundingClientRect();
      if (!RM) { cur.style.transition = "none"; cur.style.transform = "translate(" + (a.left - z.left) + "px," + (a.top - z.top) + "px)"; void cur.offsetWidth; cur.style.transition = ""; cur.style.transform = ""; }
      count(); sel(cur); var g = $(".crm", r); g.scrollTo({ left: cols[k + 1].offsetLeft - 60, behavior: RM ? "auto" : "smooth" });
    });
    count(); sel(cards[0]);
  });
  $$(".js-proc").forEach(function (r) { var bs = $$(".sw button", r), w = $(".proc", r), sm = $$("li small", r); bs.forEach(function (b) { b.addEventListener("click", function () { press(bs, b); var s = b.getAttribute("data-s"); w.setAttribute("data-s", s); sm.forEach(function (x) { x.textContent = x.getAttribute("data-" + s); }); }); }); });
  $$(".js-dash").forEach(function (r) {
    var bs = $$(".chip", r), bars = $$(".bars i", r), kp = $$(".kp b", r);
    bs.forEach(function (b, i) { b.addEventListener("click", function () { press(bs, b); var s = D.dash[i]; bars.forEach(function (x, k) { x.style.setProperty("--v", s.b[k]); }); kp.forEach(function (x, k) { x.textContent = s.k[k]; }); }); });
  });
  function start(p) { var r = p && $("[data-demo]", p); if (r && r._start) r._start(); }
  if ("IntersectionObserver" in W) { var di = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { di.unobserve(e.target); if (e.target._start) e.target._start(); } }); }, { threshold: .45 }); $$("[data-demo]").forEach(function (r) { di.observe(r); }); }

  /* ---------- projetos ---------- */
  $$("[data-shots]").forEach(function (r) { var bs = $$(".chip", r), a = $(".dsk img", r), b = $(".mob img", r); bs.forEach(function (x) { x.addEventListener("click", function () { press(bs, x); [[a, "data-d"], [b, "data-m"]].forEach(function (z) { z[0].src = x.getAttribute(z[1]); z[0].alt = x.getAttribute(z[1] + "alt"); z[0].classList.remove("sw-in"); void z[0].offsetWidth; z[0].classList.add("sw-in"); }); }); }); });
  $$(".cmp input").forEach(function (i) { var f = function () { i.parentNode.style.setProperty("--x", i.value + "%"); }; i.addEventListener("input", f); f(); });

  /* ---------- moeda ---------- */
  var mk = $$(".mkt button");
  if (mk.length) {
    var apply = function (m) { $$("[data-br]").forEach(function (x) { x.textContent = x.getAttribute("data-" + m); }); mk.forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-m") === m)); }); };
    if (get("localStorage", "dason-market") === "pt") apply("pt");
    mk.forEach(function (b) { b.addEventListener("click", function () { var m = b.getAttribute("data-m"); put("localStorage", "dason-market", m); apply(m); }); });
  }

  /* ---------- formulário ---------- */
  var f = $("#lead");
  if (f) {
    var lang = (H.lang || "pt").slice(0, 2), el = f.elements, q = new URLSearchParams(location.search), started = false, sum = $("#ferr"), T = TXT.form;
    var nq = q.get("need"), sq = q.get("s");
    if (sq && $('option[value="' + CSS.escape(sq) + '"]', el.solution)) el.solution.value = sq; else if (nq && $('option[value="' + CSS.escape(nq) + '"]', el.solution)) el.solution.value = nq;
    f.addEventListener("focusin", function () { if (!started) { started = true; track("form_start", { form: "contact" }); } });
    var budget = function () { var e = el.country.value === "Portugal" ? "eur" : (el.country.value === "Brasil" ? "brl" : ""); $$("option[data-c]", el.budget).forEach(function (o) { o.hidden = o.disabled = !!e && o.getAttribute("data-c") !== e; }); var so = el.budget.selectedOptions[0]; if (so && so.disabled) el.budget.value = ""; };
    el.country.addEventListener("change", budget); budget();
    var bad = function (n, m) { var x = el[n], id = "e-" + n, o = d.getElementById(id); if (o) o.remove(); if (!m) { x.removeAttribute("aria-invalid"); x.removeAttribute("aria-describedby"); return; } o = d.createElement("p"); o.id = id; o.className = "er"; o.textContent = m; x.closest(".fd").appendChild(o); x.setAttribute("aria-invalid", "true"); x.setAttribute("aria-describedby", id); };
    var check = function (n) { var v = n === "consent" ? el.consent.checked : el[n].value.trim(), m = ""; if (!v) m = T[n]; else if (n === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) m = T.email; bad(n, m); return !m; };
    var REQ = ["solution", "message", "name", "email", "country", "consent"];
    REQ.forEach(function (n) { el[n].addEventListener(el[n].tagName === "SELECT" || n === "consent" ? "change" : "input", function () { if (el[n].getAttribute("aria-invalid")) check(n); }); });
    f.addEventListener("submit", function (e) {
      e.preventDefault(); if (el.website.value) return;
      var fail = REQ.filter(function (n) { return !check(n); });
      if (fail.length) { sum.textContent = T.fix; sum.hidden = false; el[fail[0]].focus(); return; }
      sum.hidden = true;
      var so = el.solution.selectedOptions[0], b = $("button[type=submit]", f), lb0 = b.textContent, org = origin() || get("sessionStorage", "dason-utm") || "";
      var data = { name: el.name.value.trim(), company: el.company.value.trim(), email: el.email.value.trim(), country: el.country.value, need: so.getAttribute("data-front"), message: "Solução: " + so.getAttribute("data-pt") + (el.budget.value ? "\nFaixa de investimento: " + el.budget.value : "") + (org ? "\nOrigem: " + org : "") + "\n\n" + el.message.value.trim(), lang: lang, reply_language: lang, source: "diagnostic", page: location.pathname, consent: "Política de Privacidade lida em " + new Date().toISOString(), website: "" };
      b.disabled = true; b.textContent = T.sending;
      track("form_submit", { form: "contact", service: so.value });
      var A = W.DASON, p = CFG.preview ? new Promise(function (r) { setTimeout(function () { r({ ok: true }); }, 700); }) : (A && A.submitLead ? A.submitLead(data, $(".fts", f)) : fetch("https://formspree.io/f/xeagleya", { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) }).then(function (r) { if (!r.ok) throw 0; return { ok: true }; }));
      p.then(function (r) { if (!r || r.ok === false) throw 0; put("sessionStorage", "dason-lead", JSON.stringify({ s: so.value, t: Date.now() })); location.href = f.getAttribute("data-ok"); })
        .catch(function () { sum.textContent = T.fail; sum.hidden = false; b.disabled = false; b.textContent = lb0; sum.focus(); });
    });
  }
  /* conversão contada uma única vez por envio: recarregar ou abrir a página direto não conta */
  if (PAGE === "thanks") { var L = null; try { L = JSON.parse(get("sessionStorage", "dason-lead")); } catch (e) {} if (L) { put("sessionStorage", "dason-lead", null); track("generate_lead", { service: L.s }); } }

  /* ---------- convite do Instagram: uma vez, depois de interesse real ---------- */
  var ig = $(".ig");
  if (ig && !(+get("localStorage", "dason-ig") > Date.now())) {
    var t1 = Date.now(), shown = false, tryIg = function () {
      if (shown || Date.now() - t1 < 40000 || W.scrollY < (d.body.scrollHeight - innerHeight) * .5) return;
      if ((box && !box.hidden) || (mn && mn.classList.contains("open")) || $(".dx-on")) return;
      shown = true; ig.hidden = false; put("localStorage", "dason-ig", Date.now() + 30 * 864e5); W.removeEventListener("scroll", tryIg);
    };
    W.addEventListener("scroll", tryIg, { passive: true });
    $("button", ig).addEventListener("click", function () { ig.hidden = true; });
  }
})();
