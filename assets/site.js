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
    if (CFG.ga4 && !consent) setTimeout(function () { if (!consent && box.hidden) ckShow(false); }, 2600);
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
  var steps = $(".steps"), sli = steps ? $$("li", steps) : [], top = $(".top"), bar = $(".bar"), fin = $(".fin"), mob = $$(".shot .mob"), ctas = $$("main .btn.mag"), tk = false;
  /* faixas escuras que se abrem até as bordas e parágrafos que acendem palavra por palavra */
  var dks = RM ? [] : $$("main > .gk.sec, main > .g900.sec, main > .nxt"), defs = RM ? [] : $$(".def");
  dks.forEach(function (s) { s.classList.add("sc-x"); });
  defs.forEach(function (p) { p._w = []; Array.prototype.slice.call(p.childNodes).forEach(function (c) { if (c.nodeType !== 3) return; var f = d.createDocumentFragment(); c.textContent.split(/(\s+)/).forEach(function (w) { if (!w) return; if (/^\s+$/.test(w)) { f.appendChild(d.createTextNode(" ")); return; } var s = d.createElement("span"); s.className = "swd"; s.textContent = w; f.appendChild(s); p._w.push(s); }); p.replaceChild(f, c); }); });
  function upd() {
    tk = false;
    var y = W.scrollY, vh = innerHeight, dark = false, i, r;
    for (i = 0; i < zones.length; i++) { r = zones[i].getBoundingClientRect(); if (r.top <= 36 && r.bottom > 36) dark = zones[i].getAttribute("data-th") === "d"; }
    if (mn && mn.classList.contains("open")) dark = true;
    if (hd) hd.classList.toggle("solid", y > 24);
    if (steps) { r = steps.getBoundingClientRect(); var q = clamp((vh * .62 - r.top) / r.height, 0, 1); if (RM) q = 1; steps.style.setProperty("--p", q.toFixed(3)); sli.forEach(function (l) { l.classList.toggle("on", RM || l.getBoundingClientRect().top < vh * .62); }); }
    if (fin && !RM) { r = fin.getBoundingClientRect(); fin.style.setProperty("--fp", clamp((vh - r.top) / vh, 0, 1).toFixed(3)); }
    if (!RM) mob.forEach(function (m) { r = m.parentNode.getBoundingClientRect(); if (r.bottom > 0 && r.top < vh) m._py = (r.top + r.height / 2 - vh / 2) / vh * (innerWidth < 821 ? -23 : -46); if (m._mv) m._mv(); });
    if (top) top.classList.toggle("on", y > vh * 1.6);
    if (bar) { var ft = $(".ft"), fr = ft ? ft.getBoundingClientRect().top : 9e9, see = ctas.some(function (c) { var q = c.getBoundingClientRect(); return q.width && q.bottom > 90 && q.top < vh - 20; }), bo = fr > vh * .55 && !see; bar.classList.toggle("on", bo); d.body.classList.toggle("bar-on", bo); bar.style.setProperty("--sp", clamp(y / Math.max(1, H.scrollHeight - vh), 0, 1).toFixed(3)); }
    if (!RM) { dks.forEach(function (s) { r = s.getBoundingClientRect(); if (r.top < vh && r.bottom > 0) s.style.setProperty("--sx", ((1 - clamp((vh - r.top) / (vh * .55), 0, 1)) * (innerWidth < 821 ? 14 : 38)).toFixed(1)); });
      defs.forEach(function (p) { r = p.getBoundingClientRect(); if (r.top > vh || r.bottom < 0) { if (r.bottom < 0) p._w.forEach(function (x) { x.classList.add("on"); }); return; } var q = clamp((vh * .94 - r.top) / (vh * .34 + r.height * .5), 0, 1) * p._w.length; p._w.forEach(function (x, k) { x.classList.toggle("on", k < q); }); }); }
  }
  /* WhatsApp: mede o botão da IA e o próprio texto, para os dois ficarem lado a lado em qualquer idioma */
  function waFit() { var f = $(".dx-fab"), w = $(".wa b"); if (f && innerWidth > 820 && !d.body.classList.contains("bar-on") && f.offsetWidth) H.style.setProperty("--ai", f.offsetWidth + "px"); if (w && w.scrollWidth) H.style.setProperty("--wl", w.scrollWidth + "px"); }
  function req() { if (!tk) { tk = true; requestAnimationFrame(upd); } }
  W.addEventListener("scroll", req, { passive: true }); W.addEventListener("resize", req); waFit(); W.addEventListener("resize", waFit); if (d.fonts && d.fonts.ready) d.fonts.ready.then(waFit); upd();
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
    /* listas entram item por item */
    $$(".ticks,.kmap ul,.ktec,.faq,.nx,.svc,.steps").forEach(function (u) { Array.prototype.slice.call(u.children).forEach(function (c, k) { if (/^(LI|DETAILS)$/.test(c.tagName) && !c.classList.contains("rv")) { c.classList.add("rv"); c.style.setProperty("--d", Math.min(k, 7) * .05 + "s"); } }); });
    $$(".rv,.ln,.dv").forEach(function (el) { io.observe(el); });
    W.addEventListener("beforeprint", function () { $$(".rv,.ln,.dv").forEach(function (el) { el.classList.add("in"); }); });
  } else $$(".rv,.ln,.dv").forEach(function (el) { el.classList.add("in"); });

  /* ---------- cursor: inclinação, ímã, luz e anel (só com mouse) ---------- */
  /* ---------- abertura: projetos reais, um por vez; pausa ao interagir ---------- */
  var hr = $(".hr");
  if (hr) (function () {
    var ss = $$(".hr-s", hr), bs = $$(".hr-c button", hr), as = $$(".hr-a", hr), ps = $(".hr-p", hr), n = 0, stop = RM, tm = 0;
    function full(s) { $$("img[data-src]", s).forEach(function (m) { m.srcset = m.getAttribute("data-srcset"); m.src = m.getAttribute("data-src"); m.removeAttribute("data-src"); }); }
    function go(k) { if (k === n) return; full(ss[k]); ss.forEach(function (s, i) { s.classList.toggle("was", i === n); s.classList.toggle("on", i === k); if (i === k) { s.removeAttribute("tabindex"); s.removeAttribute("aria-hidden"); } else { s.setAttribute("tabindex", "-1"); s.setAttribute("aria-hidden", "true"); } }); bs.forEach(function (b, i) { b.setAttribute("aria-pressed", String(i === k)); }); n = k; }
    function paint() { hr.classList.toggle("stop", stop); ps.setAttribute("aria-label", ps.getAttribute(stop ? "data-b" : "data-a")); }
    function run() { clearInterval(tm); if (!stop) tm = setInterval(function () { if (!d.hidden && W.scrollY < innerHeight * .7) go((n + 1) % ss.length); }, 6200); paint(); }
    bs.forEach(function (b, i) { b.addEventListener("click", function () { stop = true; go(i); run(); track("hero_project", { project: i }); }); });
    as.forEach(function (b) { b.addEventListener("click", function () { stop = true; go((n + (+b.getAttribute("data-go")) + ss.length) % ss.length); run(); track("hero_arrow", { project: n }); }); });
    /* no celular, arrastar também troca; enquanto o dedo ou o cursor está sobre a imagem, a troca espera */
    var hf = $(".hr-f", hr), sx0 = null; hf.addEventListener("touchstart", function (e) { sx0 = e.touches[0].clientX; }, { passive: true }); hf.addEventListener("touchend", function (e) { if (sx0 === null) return; var q = e.changedTouches[0].clientX - sx0; sx0 = null; if (Math.abs(q) > 44) { stop = true; go((n + (q < 0 ? 1 : -1) + ss.length) % ss.length); run(); } }, { passive: true });
    ps.addEventListener("click", function () { stop = !stop; run(); });
    hr.addEventListener("focusin", function (e) { if (e.target.closest(".hr-v") && !stop && e.target.matches(":focus-visible")) { stop = true; run(); } });
    W.addEventListener("load", function () { setTimeout(function () { ss.forEach(full); }, 600); }); run();
    if (FINE && !RM) { var v = $(".hr-v", hr), x = 0, y = 0, tx = 0, ty = 0, rq = 0, mv = function () { x += (tx - x) * .08; y += (ty - y) * .08; v.style.setProperty("--px", x.toFixed(2)); v.style.setProperty("--py", y.toFixed(2)); rq = Math.abs(tx - x) + Math.abs(ty - y) > .003 ? requestAnimationFrame(mv) : 0; };
      hr.addEventListener("pointermove", function (e) { tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; if (!rq) rq = requestAnimationFrame(mv); }, { passive: true }); }
  })();
  /* perguntas prontas: abrem o assistente de verdade */
  $$("[data-ask]").forEach(function (b) { b.addEventListener("click", function () { var q = b.getAttribute("data-ask"), A = W.DASON; track("assistant_try", { ready: !!q }); if (A && A.ask && q) A.ask(q); else if (W.DasonAssistant) W.DasonAssistant.open(); }); });
  if (!RM) $$(".shot").forEach(function (s) {
    var a = 0, b = 0, x = 0, y = 0, on = false, raf = 0, last = 0;
    /* só pixels inteiros da tela: posição fracionada ou rotação borra a imagem */
    var m = $(".mob", s), px = function (v) { var r = W.devicePixelRatio || 1; return Math.round(v * r) / r + "px"; };
    function set() { var k = innerWidth < 821 ? .5 : 1; m.style.setProperty("--mvx", px(x * 20 * k)); m.style.setProperty("--mvy", px((m._py || 0) + y * 16 * k)); }
    m._mv = set;
    function fr(t) {
      raf = 0; var dt = last ? Math.min((t - last) / 1000, .1) : .016, k = 1 - Math.exp(-7 * dt); last = t;
      if (!FINE) { var q = s.getBoundingClientRect(); a = Math.sin(t / 1700) * .55; b = clamp((q.top + q.height / 2 - innerHeight / 2) / innerHeight * 2, -1, 1) * -.8; }
      x += (a - x) * k; y += (b - y) * k; set();
      if (on && (!FINE || Math.abs(a - x) + Math.abs(b - y) > .004)) go(); else last = 0;
    }
    function go() { if (!raf) raf = requestAnimationFrame(fr); }
    new IntersectionObserver(function (es) { on = es[es.length - 1].isIntersecting; if (on) go(); }).observe(s);
    if (FINE) W.addEventListener("pointermove", function (e) { if (!on) return; var q = s.getBoundingClientRect(); a = clamp((e.clientX - q.left - q.width / 2) / (innerWidth * .5), -1, 1); b = clamp((e.clientY - q.top - q.height / 2) / (innerHeight * .5), -1, 1); go(); }, { passive: true });
  });
  if (FINE && !RM) {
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
  var sct = $(".sct-t"); if (sct) tabs(sct, function (i, b) { track("sector_selected", { sector: b.getAttribute("data-sect") }); });
  $$(".tabs").forEach(function (t) { var s = tabs(t, function (i, b) { var p = d.getElementById(b.getAttribute("aria-controls")); start(p); }); var m = /^#demo-(\w+)/.exec(location.hash); if (m) $$("button", t).forEach(function (b, i) { if (b.getAttribute("aria-controls") === "d-" + m[1]) s(i); }); });

  /* ---------- vitrine: itens que abrem um painel e demonstrações que se contam sozinhas ---------- */
  $$("[data-sc]").forEach(function (s) {
    var own = function (x) { return x.closest("[data-sc]") === s; }, ks = $$("[data-pk]", s).filter(own), ps = $$("[data-pd]", s).filter(own), hl = $$("[data-hl]", s);
    ks.forEach(function (b) { b.addEventListener("click", function () { var k = b.getAttribute("data-pk"); ks.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); ps.forEach(function (p) { p.hidden = p.getAttribute("data-pd") !== k; }); hl.forEach(function (x) { x.classList.toggle("on", x.getAttribute("data-hl") === k); }); }); });
  });
  $$("[data-play]").forEach(function (r) {
    if (RM || !("IntersectionObserver" in W)) return;
    var it = $$("[data-s]", r), n = it.reduce(function (m, x) { return Math.max(m, +x.getAttribute("data-s")); }, 0), tm = 0, fl = r.classList.contains("x-fl"), re = $(".xre", r);
    function step(k) { it.forEach(function (x) { var s = +x.getAttribute("data-s"); x.classList.toggle("go", s <= k); x.classList.toggle("now", s === k); }); if (k < n) tm = setTimeout(function () { step(k + 1); }, fl ? 1150 : 1350); else { re.hidden = false; tm = setTimeout(function () { it.forEach(function (x) { x.classList.remove("now"); }); }, 1400); } }
    function play() { clearTimeout(tm); r.classList.add("run"); it.forEach(function (x) { x.classList.remove("go", "now"); }); tm = setTimeout(function () { step(0); }, 260); }
    re.addEventListener("click", play);
    new IntersectionObserver(function (es) { if (es.some(function (e) { return e.isIntersecting; })) { if (!r._did) { r._did = 1; play(); } } else if (!r.offsetWidth) { clearTimeout(tm); r._did = 0; } }, { threshold: .3 }).observe(r);
  });

  /* ---------- demonstrações: empresa fictícia, tudo no navegador ---------- */
  var D = TXT.demo || {};
  function press(bs, b) { bs.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); }
  function li(ul, t) { var l = d.createElement("li"); l.textContent = t; ul.appendChild(l); return l; }
  $$(".js-site").forEach(function (r) {
    var w = $(".store", r), vb = $$(".demo-t .chip", r), sw = $$(".sw", r), im = $(".s-im img", r), base = im.getAttribute("src").replace(/poltrona_.*$/, ""), bag = 0;
    vb.forEach(function (b) { b.addEventListener("click", function () { press(vb, b); w.setAttribute("data-v", b.getAttribute("data-v")); }); });
    sw.forEach(function (b) { b.addEventListener("click", function () { press(sw, b); im.src = base + "poltrona_" + b.getAttribute("data-f") + ".webp"; im.classList.remove("sw-in"); void im.offsetWidth; im.classList.add("sw-in"); $(".fn", r).textContent = b.getAttribute("data-n"); $(".pr", r).textContent = b.getAttribute("data-p"); $(".s-ok", r).textContent = ""; }); });
    $(".add", r).addEventListener("click", function () { $(".bagn", r).textContent = ++bag; $(".s-ok", r).textContent = D.ok; });
  });
  $$(".js-chat").forEach(function (r) {
    var log = $(".chat", r), ev = $(".lg2", r), bs = $$(".demo-t .chip", r), sl = $$(".ag li", r), dd2 = $$(".rc dd", r), run = 0;
    function msg(t, me) { var m = d.createElement("div"); m.className = "msg" + (me ? " me" : ""); m.textContent = t; log.appendChild(m); while (log.scrollHeight > log.clientHeight + 4 && log.children.length > 2) log.removeChild(log.firstChild); return m; }
    function field(k, v) { dd2[k].textContent = v; dd2[k].classList.remove("flash"); void dd2[k].offsetWidth; dd2[k].classList.add("flash"); }
    function act(o) { if (o.slot !== undefined) { var x = sl[o.slot], b = d.createElement("b"), m = d.createElement("small"); x.className = "nw"; $("div", x).textContent = ""; b.textContent = "Clara Nunes"; m.textContent = D.vis; $("div", x).appendChild(b); $("div", x).appendChild(m); } if (o.st !== undefined) field(1, D.sts[o.st]); if (o.ow !== undefined) field(2, D.ow[o.ow]); }
    function play(i, quiet) {
      var my = ++run, t = 0, q = quiet || RM; press(bs, bs[i]); log.textContent = ""; ev.textContent = ""; sl[3].className = ""; $("div", sl[3]).textContent = D.free; dd2[1].textContent = D.sts[0]; dd2[2].textContent = D.ow[0];
      function at(ms, f) { if (q) { f(); return; } t += ms; setTimeout(function () { if (my === run) f(); }, t); }
      D.chat[i].m.forEach(function (m) {
        if (m[0]) at(550, function () { msg(m[1], true); });
        else { var ty; if (!q) at(400, function () { ty = msg("", false); ty.className = "msg ty"; ty.innerHTML = "<i></i><i></i><i></i>"; }); at(950, function () { if (ty) ty.remove(); msg(m[1], false); }); }
        if (m[2]) at(250, function () { li(ev, m[2]); }); if (m[3]) at(200, function () { act(m[3]); });
      });
    }
    bs.forEach(function (b, i) { b.addEventListener("click", function () { r.setAttribute("data-u", 1); play(i); }); });
    play(0, true); r._start = function () { if (!r.getAttribute("data-u")) play(0); };
  });
  $$(".js-crm").forEach(function (r) {
    var cards = $$(".card", r), cols = $$(".col", r), go = $(".go", r), use = $(".use", r), dr = $(".dr", r), hs = $(".hs", r), cur = null;
    function count() { cols.forEach(function (c) { $("h5 span", c).textContent = $$(".card", c).length; }); }
    function sel(c) {
      cur = c; press(cards, c); var k = cols.indexOf(c.parentNode), n = c.getAttribute("data-n");
      $(".dt .av", r).textContent = n.split(" ").map(function (x) { return x[0]; }).join(""); $(".dn", r).textContent = n; $(".dd1", r).textContent = c.getAttribute("data-t"); $(".dp", r).textContent = c.getAttribute("data-p");
      $(".sg", r).textContent = D.sg[k]; dr.hidden = true; dr.textContent = D.dr[k].replace("{n}", n.split(" ")[0]); use.textContent = D.use; use.disabled = false; hs.textContent = ""; D.hs.slice(0, Math.min(3, k + 1)).forEach(function (t) { li(hs, t); }); go.hidden = k === 3;
    }
    cards.forEach(function (c) { c.addEventListener("click", function () { sel(c); }); });
    use.addEventListener("click", function () { dr.hidden = false; use.textContent = D.sent; use.disabled = true; });
    go.addEventListener("click", function () {
      var k = cols.indexOf(cur.parentNode); if (k > 2) return; var a = cur.getBoundingClientRect(); cols[k + 1].insertBefore(cur, cols[k + 1].children[1] || null); var z = cur.getBoundingClientRect();
      if (!RM) { cur.style.transition = "none"; cur.style.transform = "translate(" + (a.left - z.left) + "px," + (a.top - z.top) + "px)"; void cur.offsetWidth; cur.style.transition = ""; cur.style.transform = ""; }
      count(); sel(cur); var g = $(".crm", r); g.scrollTo({ left: cols[k + 1].offsetLeft - 60, behavior: RM ? "auto" : "smooth" });
    });
    count(); sel(cards[2]);
  });
  $$(".js-proc").forEach(function (r) {
    var w = $(".flow", r), bs = $$(".demo-t .chip", r), ns = $$(".fl li", r), ps = $$(".fl path[data-a]", r), run = 0, S = [[0], [1, 2], [3], [4, 5]];
    function clear() { run++; ns.forEach(function (n) { n.classList.remove("on", "dn"); }); ps.forEach(function (p) { p.classList.remove("on"); }); }
    function mode(v) { w.setAttribute("data-v", v); $$("[data-0]", r).forEach(function (x) { x.textContent = x.getAttribute("data-" + v); }); $(".run", r).disabled = v === "0"; clear(); }
    function go() { clear(); var my = run; S.forEach(function (st, k) { setTimeout(function () { if (my !== run) return; ns.forEach(function (n, i) { var on = st.indexOf(i) >= 0; if (n.classList.contains("on") && !on) n.classList.add("dn"); n.classList.toggle("on", on); }); ps.forEach(function (p) { if (k && st.indexOf(+p.getAttribute("data-b")) >= 0) p.classList.add("on"); }); }, RM ? 0 : k * 1000); }); setTimeout(function () { if (my === run) ns.forEach(function (n) { n.classList.remove("on"); n.classList.add("dn"); }); }, RM ? 0 : 4300); }
    bs.forEach(function (b) { b.addEventListener("click", function () { r.setAttribute("data-u", 1); press(bs, b); mode(b.getAttribute("data-v")); }); });
    $(".run", r).addEventListener("click", function () { r.setAttribute("data-u", 1); go(); });
    r._start = function () { if (!r.getAttribute("data-u") && !RM) go(); };
  });
  $$(".js-dash").forEach(function (r) {
    var bs = $$(".win .chip", r), kp = $$(".kp b", r), hb = $$(".hb i", r), lc = $(".lc", r), pt = $(".pt", r), tt = $(".tt", r), cur = 0, at = 11;
    function xy(i) { var l = D.dash[cur].l, m = Math.max.apply(0, l) * 1.12; return [i / 11 * 100, 100 - l[i] / m * 100]; }
    function mark(i) { at = i; var p = xy(i); pt.style.left = p[0] + "%"; pt.style.top = p[1] + "%"; tt.style.left = clamp(p[0], 9, 91) + "%"; tt.style.top = p[1] + "%"; tt.textContent = lc.getAttribute("data-w") + " " + (i + 1) + " · " + D.dash[cur].l[i]; }
    function draw() { var s = D.dash[cur], o = "", i, p, q; for (i = 0; i < 12; i++) { p = xy(i); p = [p[0] * 6, p[1] * 2.2]; if (!i) o = "M" + p; else { var c = (p[0] + q[0]) / 2; o += "C" + c + " " + q[1] + " " + c + " " + p[1] + " " + p; } q = p; } $(".li", r).setAttribute("d", o); $(".ar", r).setAttribute("d", o + "L600 220L0 220Z"); kp.forEach(function (x, k) { x.textContent = s.k[k]; }); hb.forEach(function (x, k) { x.style.setProperty("--v", s.p[k]); }); mark(at); }
    bs.forEach(function (b, i) { b.addEventListener("click", function () { cur = i; press(bs, b); draw(); }); });
    lc.addEventListener("pointermove", function (e) { var z = lc.getBoundingClientRect(); mark(clamp(Math.round((e.clientX - z.left) / z.width * 11), 0, 11)); }); lc.addEventListener("pointerdown", function (e) { var z = lc.getBoundingClientRect(); mark(clamp(Math.round((e.clientX - z.left) / z.width * 11), 0, 11)); });
    draw();
  });
  function start(p) { var r = p && $("[data-demo]", p); if (r && r._start) r._start(); }
  if ("IntersectionObserver" in W) { var di = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { di.unobserve(e.target); if (e.target._start) e.target._start(); } }); }, { threshold: .45 }); $$("[data-demo]").forEach(function (r) { di.observe(r); }); }

  /* ---------- projetos ---------- */
  $$("[data-shots]").forEach(function (r) { var bs = $$(".chip", r), a = $(".dsk img", r), b = $(".mob img", r); bs.forEach(function (x) { x.addEventListener("click", function () { press(bs, x); [[a, "data-d"], [b, "data-m"]].forEach(function (z) { var sw = function (el, k) { ["srcset", "src"].forEach(function (p) { if (el[p]) el.setAttribute(p, el.getAttribute(p).replace(/\S+(?=-\d+\.webp)/g, x.getAttribute(k))); }); }; if (z[1] === "data-d") sw($(".dsk source", r), "data-t"); sw(z[0], z[1]); z[0].alt = x.getAttribute(z[1] + "alt"); z[0].classList.remove("sw-in"); void z[0].offsetWidth; z[0].classList.add("sw-in"); }); }); }); });
  /* vídeos dos cases: só baixam quando aparecem, param fora da tela e têm botão de pausa */
  $$("[data-vids]").forEach(function (r) {
    var vs = $$("video", r), b = $(".kb", r), stop = RM || !("IntersectionObserver" in W);
    function ui() { r.classList.toggle("on", !stop); b.setAttribute("aria-label", b.getAttribute(stop ? "data-b" : "data-a")); }
    function run(v) { if (!v.src) v.src = v.getAttribute("data-src"); var p = v.play(); if (p) p.catch(function () { if (v.paused && v._in) { stop = true; ui(); } }); }
    function all() { vs.forEach(function (v) { if (v._in && !stop) run(v); else v.pause(); }); }
    if ("IntersectionObserver" in W) { var io3 = new IntersectionObserver(function (es) { es.forEach(function (e) { e.target._in = e.isIntersecting; }); all(); }, { threshold: .25 }); vs.forEach(function (v) { io3.observe(v); }); }
    else vs.forEach(function (v) { v._in = v.offsetWidth > 0; });
    b.addEventListener("click", function () { stop = !stop; ui(); all(); }); ui();
  });
  $$("[data-prato]").forEach(function (r) {
    var bs = $$(".lv-l button", r), g = $$(".pt [class^=g]", r);
    function up(n) { g.forEach(function (x, k) { x.classList.toggle("up", k === n); }); }
    bs.forEach(function (b, n) { b.addEventListener("click", function () { press(bs, b); up(n); }); });
    if (RM || !("IntersectionObserver" in W)) { r.classList.add("in"); up(0); }
    else new IntersectionObserver(function (es, o) { if (es.some(function (e) { return e.isIntersecting; })) { o.disconnect(); r.classList.add("in"); setTimeout(function () { up(0); }, 900); } }, { threshold: .35 }).observe($(".pt", r));
  });
  $$("[data-live]").forEach(function (r) {
    var b = $(".lv-b", r), c = $("canvas", r), w = r.closest(".lv"), ch = $(".chips", w), tx = $(".lv-x", w), hint = $(".lv-d", r), bs = $$(".chip", ch), s, vis = true, last = 0, n = 0, sum = 0;
    var V = { corpo: { y: .05, d: 4.7, rot: -.35, fib: .45, ner: .2, scan: 1, pet: .9 }, nervos: { y: .42, d: 2.9, rot: 2.65, ner: 1.35, corpo: .4, curvas: .3, nuvem: .06, pet: 1 }, fibras: { y: .42, d: 2.8, rot: 2.55, fib: 1, ner: .5 }, meridianos: { y: .45, d: 3.1, rot: -.42, mer: 1, pts: .8 }, agulha: { x: .33, y: .19, d: .82, rot: .6, mer: 1, foco: "PC", pts: .9, ag: 1, agPonto: "PC6", ner: .18 }, sinal: { x: .12, y: .45, d: 2.5, rot: .6, ner: 1, corpo: .42, curvas: .3, sig: 1, sigVolta: 1, pet: 1 } };
    function fail() { s = null; r.classList.remove("go"); b.hidden = true; ch.hidden = true; hint.hidden = true; tx.hidden = false; tx.textContent = r.getAttribute("data-err"); }
    function loop(t) {
      if (!s) return; requestAnimationFrame(loop); var dt = Math.min(.1, (t - last) / 1e3); last = t; if (!vis || d.hidden) { n = Math.min(n, 1); return; }
      if (n < 40) { n++; if (n > 4) sum += dt; if (n === 40) { var m = sum / 36; if (m > .098 && !W.DASON_FORCE3D) return fail(); if (m > .042) { s.leve = true; s.dpr = 1; s.modo(s.movel); } } }
      s.quadro(dt);
    }
    b.addEventListener("click", function () {
      b.disabled = true; b.textContent = b.getAttribute("data-w");
      import(new URL(r.getAttribute("data-js"), d.baseURI).href).then(function (M) {
        if (!M.Corpo3D.suportado()) throw 0; var x = new M.Corpo3D(c, { reduzido: RM, movel: false });
        return x.carregar(new URL(r.getAttribute("data-bin"), d.baseURI).href).then(function () { s = x; });
      }).then(function () {
        s.topoPx = 10; s.redimensionar(); s.ir(V.corpo, true); s.emergir(true); r.classList.add("go"); ch.hidden = tx.hidden = hint.hidden = false; bs[0].focus({ preventScroll: true });
        last = performance.now(); requestAnimationFrame(loop); new IntersectionObserver(function (es) { vis = es[es.length - 1].isIntersecting; }).observe(r); W.addEventListener("resize", function () { if (s) s.redimensionar(); });
      }).catch(fail);
    });
    bs.forEach(function (x) { x.addEventListener("click", function () { press(bs, x); tx.textContent = x.getAttribute("data-tx"); if (s) { s.apressar(); s.ir(V[x.getAttribute("data-k")]); } }); });
    var x0 = null, g0; c.addEventListener("pointerdown", function (e) { if (!s) return; x0 = e.clientX; g0 = s.giroA || 0; c.setPointerCapture(e.pointerId); }); c.addEventListener("pointermove", function (e) { if (x0 !== null && s) s.giroA = g0 + (e.clientX - x0) * .009; }); ["pointerup", "pointercancel"].forEach(function (k) { c.addEventListener(k, function () { x0 = null; }); });
  });
  $$(".cmp").forEach(function (c) {
    var r = $("input", c), bs = $$(".cmpb .chip", c.closest(".ba")), t;
    function to(v, an) { clearTimeout(t); c.classList.toggle("mv", !!an && !RM); r.value = v; c.style.setProperty("--x", v + "%"); bs.forEach(function (b) { b.setAttribute("aria-pressed", String(+b.getAttribute("data-x") === +v)); }); }
    r.addEventListener("input", function () { to(r.value, false); });
    bs.forEach(function (b) { b.addEventListener("click", function () { to(b.getAttribute("data-x"), true); }); });
    /* ao entrar na tela, mostra o antes e revela o depois uma única vez */
    if (!RM) { to(100, false); new IntersectionObserver(function (es, o) { if (es.some(function (e) { return e.isIntersecting; })) { o.disconnect(); t = setTimeout(function () { to(0, true); }, 1500); } }, { threshold: .55 }).observe(c); }
  });

  /* ---------- moeda ---------- */
  // no computador, as listas completas abrem e fecham juntas, para comparar os níveis lado a lado
  $$(".pl-f summary").forEach(function (m) { m.addEventListener("click", function (e) { if (!matchMedia("(min-width:901px)").matches) return; e.preventDefault(); var o = !m.parentNode.open; $$(".pl-f details").forEach(function (x) { x.open = o; }); }); });
  var mk = $$(".mkt button");
  if (mk.length) {
    var apply = function (m) { $$("[data-br]").forEach(function (x) { x.textContent = x.getAttribute("data-" + m); }); mk.forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-m") === m)); }); d.dispatchEvent(new CustomEvent("dason:market", { detail: m })); };
    if (get("localStorage", "dason-market") === "pt") apply("pt");
    mk.forEach(function (b) { b.addEventListener("click", function () { var m = b.getAttribute("data-m"); put("localStorage", "dason-market", m); apply(m); }); });
  }

  /* ---------- calculadora: "Monte o seu projeto" (dados em offers.py) ---------- */
  if (matchMedia("(max-width:900px)").matches) $$(".fvd").forEach(function (x) { x.open = false; });
  function calcApp(cf, Q, opt) {
    var KEY = "dason-quote", mkt = get("localStorage", "dason-market") === "pt" ? 1 : 0, st = { b: Q.start, a: {}, m: false }, shown = 0, raf = 0, began = false, ex = false;
    var sm = $(".c-s", cf), li = $(".c-i", sm), val = $(".c-v", sm), mon = $(".c-m", sm), mt = $(".c-t input", sm), dv = $(".c-d", sm), hint = $(".c-h", sm), cb = opt.bar, fp = $(".c-fp", cf);
    var base = function (id) { return Q.bases.filter(function (x) { return x.id === id; })[0]; }, add = function (id) { return Q.adds.filter(function (x) { return x.id === id; })[0]; };
    var num = function (v) { return String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, "."); }, fmt = function (v, k) { k = k === undefined ? mkt : k; return k ? num(v) + "\u00a0€" : "R$\u00a0" + num(v); };
    var able = function (a, b) { return !a.on || a.on.indexOf(b.id) > -1; }, inc = function (a, b) { return !!b.inc && b.inc.indexOf(a.id) > -1; }, max = function (a, b) { return (a.mx && a.mx[b.id]) || a.max || 1; };
    var pages = function (b) { return (b.pg || 0) + (st.a.page || 0); };
    var unit = function (a, b) { return (a.bb && a.bb[b.id]) || (a.b2 && pages(b) > 5 ? a.b2 : a.b); };
    function sums(k) {
      var b = base(st.b), r = { one: b.b ? b.b[k] : 0, fix: b.b ? 0 : (b.m ? b.m[k] : 0), opt: b.b && b.m ? b.m[k] : 0, l: [], e: [] };
      Q.adds.forEach(function (a) { var q = st.a[a.id]; if (!q) return; var p = unit(a, b); if (!p && !a.m) { r.e.push(a); return; } if (p) r.one += p[k] * q; if (a.m) r[a.req ? "fix" : "opt"] += a.m[k] * q; r.l.push([a, q, p ? p[k] * q : 0, a.req ? a.m[k] : 0]); });
      return r;
    }
    function text(k) {   /* sempre em português: é o que a equipe lê */
      var b = base(st.b), r = sums(k), o = ["Projeto montado no site (" + (Q.np ? "sob proposta" : "estimativa, " + (k ? "Portugal" : "Brasil")) + "):", "- " + b.p + (Q.np ? "" : ": " + (!b.b && !b.m ? "sob proposta" : b.b ? fmt(b.b[k], k) : fmt(b.m[k], k) + "/mês"))];
      r.l.forEach(function (x) { o.push("- " + (x[1] > 1 ? x[1] + " x " : "") + x[0].p + ": " + (x[2] ? fmt(x[2], k) : fmt(x[3], k) + "/mês")); });
      if (r.e.length) o.push((Q.np ? "Precisa de: " : "Sob avaliação: ") + r.e.map(function (a) { return a.p; }).join(", "));
      if (!Q.np) { if (r.one) o.push((!b.b && !b.m ? "Adicionais estimados: " : "Total estimado: ") + fmt(r.one, k)); if (r.fix) o.push("Serviço mensal: " + fmt(r.fix, k) + "/mês"); if (r.opt) o.push("Mensalidade opcional: " + fmt(r.opt, k) + "/mês (" + (st.m ? "quer incluir" : "não marcada") + ")"); }
      return o.join("\n").replace(/\u00a0/g, " ");
    }
    function row(n, v, c) { var x = d.createElement("li"), s = d.createElement("span"), w = d.createElement("span"); if (c) x.className = c; s.textContent = n; w.textContent = v; x.appendChild(s); x.appendChild(w); li.appendChild(x); }
    function tween(to) {
      cancelAnimationFrame(raf); var set = function (v) { val.textContent = fmt(v); if (cb) $("span", cb).textContent = fmt(v); if (opt.sum) opt.sum(fmt(v)); };
      if (RM || !shown || d.hidden) { shown = to; set(to); return; }
      var from = shown, t0 = 0; shown = to;
      raf = requestAnimationFrame(function step(t) { t0 = t0 || t; var p = Math.min(1, (t - t0) / 420), z = 1 - Math.pow(1 - p, 3); set(p < 1 ? from + (to - from) * z : to); if (p < 1) raf = requestAnimationFrame(step); });
    }
    /* desenho do projeto: cada página é uma folha, cada idioma uma camada, cada função um ponto */
    function draw(b, r) {
      var lin = dv.classList.contains("lin"), n = lin ? 1 : pages(b), g = (b.lg || 1) + (st.a.lang || 0), dots = r.l.filter(function (x) { return x[0].id !== "page" && x[0].id !== "lang"; }).reduce(function (s, x) { return s + x[1]; }, 0) + (lin ? 0 : (b.inc || []).length), ev = r.e.length;
      var want = { p: n, o: dots + (b.pg || lin ? 0 : 1), e: ev }; dv.style.setProperty("--lg", g - 1); dv.setAttribute("data-g", Math.min(4, g));
      ["p", "o", "e"].forEach(function (c) { var now = $$("i." + c + ":not(.out)", dv); for (var k = now.length; k < want[c]; k++) { var x = d.createElement("i"); x.className = c + (RM ? "" : " new"); var next = c === "p" ? $("i.o,i.e", dv) : c === "o" ? $("i.e", dv) : null; dv.insertBefore(x, next); } for (k = now.length - 1; k >= want[c]; k--) now[k].remove(); });
    }
    function view(b, r) {
      var l = [{ k: "b" + b.id, n: b.n, v: Q.np ? "" : b.b ? fmt(b.b[mkt]) : fmt(b.m[mkt]) + Q.mo, p: pages(b), g: (b.lg || 1) + (st.a.lang || 0) }];
      r.l.forEach(function (x) { l.push({ k: x[0].id, n: (x[1] > 1 ? x[1] + " × " : "") + x[0].n, v: x[2] ? fmt(x[2]) : fmt(x[3]) + Q.mo }); });
      r.e.forEach(function (a) { l.push({ k: a.id, n: a.n, v: Q.np ? "" : Q.t.evn, e: 1 }); });
      return { l: l, np: Q.np };
    }
    function sync() {
      var b = base(st.b), r;
      Q.adds.forEach(function (a) {
        var el = $('[data-a="' + a.id + '"]', cf), ok = able(a, b), i = inc(a, b), ck = $("input", el), pr = $(".ad-p", el);
        el.hidden = !ok || !!(a.x && !ex && st.b !== "ess" && !st.a[a.id]); if (!ok || i) delete st.a[a.id]; if (st.a[a.id] > max(a, b)) st.a[a.id] = max(a, b);
        el.classList.toggle("inc", i); el.classList.toggle("on", !!st.a[a.id]);
        if (ck) { ck.checked = i || !!st.a[a.id]; ck.disabled = i; } else { $("output", el).textContent = st.a[a.id] || 0; $('[data-q="-1"]', el).disabled = !st.a[a.id]; $('[data-q="1"]', el).disabled = (st.a[a.id] || 0) >= max(a, b); }
        if (pr && !opt.on && !a.b && !a.m && !Q.np) pr.textContent = i ? Q.t.incl : Q.t.evl;
        if (pr && !Q.np && (a.b || a.m)) pr.textContent = i ? Q.t.incl : "+ " + (a.b ? fmt(unit(a, b)[mkt]) : fmt(a.m[mkt]) + Q.mo);
      });
      var ab = $(".c-all", cf); if (ab) ab.hidden = ex || st.b === "ess" || !Q.adds.some(function (a) { return a.x && able(a, b) && !st.a[a.id]; });
      $$('input[type="radio"]', cf).forEach(function (x) { x.checked = x.value === st.b; });
      if (fp) fp.hidden = st.b !== "ess";
      $$(".c-y", sm).forEach(function (x) { x.hidden = x.getAttribute("data-b") !== st.b; });
      r = sums(mkt); li.textContent = "";
      var bq = !b.b && !b.m; row(b.n, Q.np ? (opt.on ? "" : Q.t.prop) : bq ? Q.t.prop : b.b ? fmt(b.b[mkt]) : fmt(b.m[mkt]) + Q.mo, "b");
      r.l.forEach(function (x) { row((x[1] > 1 ? x[1] + " × " : "") + x[0].n, x[2] ? fmt(x[2]) : fmt(x[3]) + Q.mo); });
      r.e.forEach(function (a) { row(a.n, Q.np ? (opt.on ? "" : Q.t.evl) : Q.t.evn, "e"); });
      if (!Q.np) {
        var cq = $(".c-q", sm); if (cq) cq.hidden = !bq;
        if (bq) { cancelAnimationFrame(raf); shown = 0; val.textContent = Q.t.prop; if (cb) $("span", cb).textContent = Q.t.prop; } else tween(r.one || r.fix); if (!r.one && !bq) { cancelAnimationFrame(raf); val.textContent = fmt(r.fix) + Q.mo; if (cb) $("span", cb).textContent = val.textContent; if (opt.sum) opt.sum(val.textContent); }
        var per = (r.one ? r.fix : 0) + (st.m ? r.opt : 0); mon.hidden = !per; mon.textContent = per ? "+ " + fmt(per) + Q.mo : ""; if (bq) { mon.hidden = !r.one; mon.textContent = r.one ? Q.t.plus + ": " + fmt(r.one) : ""; }
        var tg = $(".c-t", sm); tg.hidden = !r.opt; $("span", tg).textContent = tg.getAttribute("data-l") + " (" + fmt(r.opt) + Q.mo + ")"; mt.checked = st.m;
      }
      if (hint) { var pre = base("pre"), like = 0; ["page", "lang", "crm", "anim", "form"].forEach(function (k) { if (st.a[k]) like += unit(add(k), b)[mkt] * st.a[k]; }); hint.hidden = !(st.b === "pro" && pages(b) <= 10 && b.b[mkt] + like >= pre.b[mkt] * .9); }
      draw(b, r); if (opt.view && (!opt.on || opt.on())) opt.view(view(b, r));
      if (!opt.on || opt.on()) put("sessionStorage", KEY, JSON.stringify({ s: Q.s, st: st, text: text(mkt), lines: $$("li", li).map(function (x) { return [x.firstChild.textContent, x.lastChild.textContent]; }), total: Q.np || bq ? "" : r.one ? fmt(r.one) : fmt(r.fix) + Q.mo, month: per ? fmt(per) + Q.mo : "", c: mkt ? "Portugal" : "Brasil", np: Q.np }));
      $(".c-go", sm).href = $(".c-go", sm).href.replace(/([?&]s=)[^&]*/, "$1" + (st.b === "ess" ? "essential" : Q.s));
    }
    function touch() { if (!began) { began = true; track("quote_start", { service: Q.s }); } sync(); }
    if (!Q.np) $(".c-t", sm).setAttribute("data-l", $(".c-t span", sm).textContent);
    try { var old = JSON.parse(get("sessionStorage", KEY)); if (old && (old.s === Q.s || !opt.on) && base(old.st.b)) { st = old.st; if (old.s !== Q.s) Object.keys(st.a).forEach(function (k) { if (!Q.adds.some(function (a) { return a.id === k; })) delete st.a[k]; }); } } catch (e) {}
    cf.addEventListener("submit", function (e) { e.preventDefault(); });
    cf.addEventListener("change", function (e) { var x = e.target; if (x.type === "radio") st.b = x.value; else if (x === mt) st.m = x.checked; else if (x.type === "checkbox") { if (x.checked) st.a[x.value] = 1; else delete st.a[x.value]; } touch(); });
    cf.addEventListener("click", function (e) {
      var q = e.target.closest("[data-q]"); if (q) { var id = q.closest("[data-a]").getAttribute("data-a"), n = (st.a[id] || 0) + +q.getAttribute("data-q"); if (n > 0) st.a[id] = n; else delete st.a[id]; touch(); if (q.disabled) { var o = $$("[data-q]", q.parentNode).filter(function (x) { return !x.disabled; })[0]; if (o) o.focus(); } return; }
      if (e.target.closest(".c-all")) { ex = true; sync(); var fx = $$("[data-x]:not([hidden])", cf)[0]; if (fx) { fx = $("input,button:not([disabled])", fx); if (fx) fx.focus({ preventScroll: true }); } return; }
      if (e.target.closest(".c-r")) { st = { b: Q.start, a: {}, m: false }; ex = false; sync(); if (opt.reset) opt.reset(); return; }
      if (e.target.closest(".c-h button")) { st.b = "pre"; st.a.page = 0; delete st.a.page; delete st.a.lang; touch(); }
    });
    if (!opt.on) $$("[data-pick]").forEach(function (a) { a.addEventListener("click", function () { st.b = a.getAttribute("data-pick"); var p = a.getAttribute("data-padd"); if (p) st.a[p] = 1; touch(); track("quote_pick", { service: Q.s, option: st.b }); }); });
    $(".c-go", sm).addEventListener("click", function () { track("quote_request", { service: Q.s, option: st.b }); });
    d.addEventListener("dason:market", function (e) { mkt = e.detail === "pt" ? 1 : 0; shown = 0; sync(); });
    /* no celular, a estimativa acompanha a rolagem enquanto o resumo não aparece */
    if (cb && W.IntersectionObserver) { var inC = false, inS = false, upd = function () { var on = inC && !inS; cb.classList.toggle("on", on); d.body.classList.toggle("calc-on", inC || inS); };
      new IntersectionObserver(function (es) { es.forEach(function (e) { inC = e.isIntersecting; }); upd(); }, { rootMargin: "-45% 0px -45% 0px" }).observe($(".c-in", cf));
      new IntersectionObserver(function (es) { es.forEach(function (e) { inS = e.isIntersecting; }); upd(); }, { rootMargin: "0px 0px -90px 0px" }).observe(sm); }
    sync();
    return { sync: sync, np: Q.np };
  }
  if (TXT.calc && $(".cg")) calcApp($(".cg"), TXT.calc, { bar: $(".c-bar") });

  /* ---------- Home: a calculadora em quatro passos ---------- */
  var wz = $(".wz");
  if (wz && TXT.calcs) (function () {
    var step = 1, cur = null, apps = {}, tot = "", nav = $(".wz-n", wz), tt = $(".wz-t", wz), nx = $('[data-w="1"]', nav), vn = $(".vn", wz), vt = $(".vt b", wz), seen = {}, one = $(".wz-b1", wz), pg = $$(".wz-p li", wz), live = $(".wz-l", wz);
    TXT.calcs.forEach(function (Q) { var f = $('.wzf[data-s="' + Q.s + '"]', wz); apps[Q.s] = { f: f, app: calcApp(f, Q, { on: function () { return cur === Q.s; }, sum: function (v) { if (cur === Q.s) { tot = v; tt.textContent = v; vt.textContent = v; } }, view: function (o) { paint(o); }, reset: function () { go(1); } }) }; });
    /* o projeto se desenha: ponto (escolha), linha (o que entra), estrutura (o conjunto) */
    function paint(o) {
      var now = {}; vn.textContent = "";
      o.l.forEach(function (x) {
        var li = d.createElement("li"), a = d.createElement("b"), v = d.createElement("span"); now[x.k] = 1; li.className = (x.e ? "e" : "") + (seen[x.k] || RM ? "" : " new"); a.textContent = x.n; v.textContent = x.v; li.appendChild(a); li.appendChild(v);
        if (x.p) { var s = d.createElement("div"); s.className = "vs g" + Math.min(3, x.g); for (var i = 0; i < x.p; i++) { var f = d.createElement("i"); if (!RM && i >= (seen.pages || 0)) { f.className = "new"; f.style.animationDelay = (i - (seen.pages || 0)) * 45 + "ms"; } s.appendChild(f); } li.appendChild(s); now.pages = x.p; }
        vn.appendChild(li);
      });
      seen = now; wz.classList.toggle("np", !!o.np);
    }
    function go(n, quiet) {
      step = n; one.hidden = n > 1; nav.hidden = n < 2; wz.setAttribute("data-step", n);
      Object.keys(apps).forEach(function (k) { var f = apps[k].f; f.hidden = n < 2 || k !== cur; $$("[data-st]", f).forEach(function (x) { x.hidden = +x.getAttribute("data-st") !== n; }); $(".c-in", f).hidden = n > 3; });
      pg.forEach(function (l, i) { l.className = i + 1 < n ? "done" : i + 1 === n ? "now" : ""; });
      nx.hidden = n > 3; nx.textContent = nx.getAttribute(n === 3 ? "data-f" : "data-l"); tt.hidden = n < 2 || n > 3 || (cur && apps[cur].app.np);
      if (quiet) return;
      live.textContent = live.getAttribute("data-l").replace("{n}", n);
      var h = n === 1 ? $(".wq", one) : n < 4 ? $('[data-st="' + n + '"] legend', apps[cur].f) : $(".c-s", apps[cur].f); if (h) h.focus({ preventScroll: true });
      var y = $(".wz-p", wz).getBoundingClientRect().top; if (y < 70 || y > innerHeight * .6) W.scrollTo({ top: W.scrollY + y - 96, behavior: RM ? "auto" : "smooth" });
      track("quote_step", { step: n, service: cur || "" });
    }
    $$("[data-go]", one).forEach(function (a) { a.addEventListener("click", function (e) { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); cur = a.getAttribute("data-go"); apps[cur].app.sync(); go(2); }); });
    nav.addEventListener("click", function (e) { var b = e.target.closest("[data-w]"); if (b) go(step + +b.getAttribute("data-w")); });
    go(1, true);
    new IntersectionObserver(function (es) { es.forEach(function (e) { d.body.classList.toggle("calc-on", e.isIntersecting); }); }, { rootMargin: "-30% 0px -30% 0px" }).observe(wz);
  })();

  /* ---------- explicações: um toque no termo sublinhado ---------- */
  if (TXT.gl) (function () {
    var box = null, by = null;
    function shut(f) { if (!box) return; box.remove(); box = null; by.setAttribute("aria-expanded", "false"); by.removeAttribute("aria-describedby"); if (f) by.focus(); by = null; }
    d.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest(".tm"); if (!b) { if (box && !box.contains(e.target)) shut(); return; }
      var same = b === by; shut(); if (same) return;
      by = b; box = d.createElement("div"); box.className = "tmb"; box.id = "tmb"; box.setAttribute("role", "status"); var s = d.createElement("b"), p = d.createElement("p"); s.textContent = b.textContent; p.textContent = TXT.gl[b.getAttribute("data-g")]; box.appendChild(s); box.appendChild(p); d.body.appendChild(box);
      b.setAttribute("aria-expanded", "true"); b.setAttribute("aria-describedby", "tmb");
      var r = b.getBoundingClientRect(), w = box.offsetWidth, h = box.offsetHeight, up = r.bottom + h + 24 > innerHeight && r.top > h + 90;
      box.style.left = clamp(r.left + r.width / 2 - w / 2, 12, innerWidth - w - 12) + "px"; box.style.top = (up ? r.top - h - 10 : r.bottom + 10) + "px";
      track("term_open", { term: b.getAttribute("data-g") });
    });
    d.addEventListener("keydown", function (e) { if (e.key === "Escape") shut(true); });
    W.addEventListener("scroll", function () { if (box && by) { var r = by.getBoundingClientRect(); if (r.bottom < 60 || r.top > innerHeight) shut(); else box.style.top = (box.getBoundingClientRect().top < r.top ? r.top - box.offsetHeight - 10 : r.bottom + 10) + "px"; } }, { passive: true }); W.addEventListener("resize", function () { shut(); });
  })();

  /* ---------- formulário ---------- */
  var f = $("#lead");
  if (f) {
    var lang = (H.lang || "pt").slice(0, 2), el = f.elements, q = new URLSearchParams(location.search), started = false, sum = $("#ferr"), T = TXT.form;
    var nq = q.get("need"), sq = q.get("s");
    if (sq && $('option[value="' + CSS.escape(sq) + '"]', el.solution)) el.solution.value = sq; else if (nq && $('option[value="' + CSS.escape(nq) + '"]', el.solution)) el.solution.value = nq;
    var sg = (TXT.seg || {})[q.get("seg")]; if (sg && !el.company.value) el.company.value = sg;
    f.addEventListener("focusin", function () { if (!started) { started = true; track("form_start", { form: "contact" }); } });
    var budget = function () { var e = el.country.value === "Portugal" ? "eur" : (el.country.value === "Brasil" ? "brl" : ""); $$("option[data-c]", el.budget).forEach(function (o) { o.hidden = o.disabled = !!e && o.getAttribute("data-c") !== e; }); var so = el.budget.selectedOptions[0]; if (so && so.disabled) el.budget.value = ""; };
    el.country.addEventListener("change", budget); budget();
    var bad = function (n, m) { var x = el[n], id = "e-" + n, o = d.getElementById(id); if (o) o.remove(); if (!m) { x.removeAttribute("aria-invalid"); x.removeAttribute("aria-describedby"); return; } o = d.createElement("p"); o.id = id; o.className = "er"; o.textContent = m; x.closest(".fd").appendChild(o); x.setAttribute("aria-invalid", "true"); x.setAttribute("aria-describedby", id); };
    var check = function (n) { var v = n === "consent" ? el.consent.checked : el[n].value.trim(), m = ""; if (!v) m = T[n]; else if (n === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) m = T.email; bad(n, m); return !m; };
    var QT = null; try { if (q.get("q") === "1") QT = JSON.parse(get("sessionStorage", "dason-quote")); } catch (e) {}
    var REQ = ["solution", "message", "name", "email", "country", "consent"];
    if (QT && QT.text) (function () {
      var X = TXT.q, bx = d.createElement("div"), mf = el.message.closest(".fd"), lb = $("label", mf), was = lb.firstChild.nodeValue, h = d.createElement("h2"), ul = d.createElement("ul"), rm = d.createElement("button");
      bx.className = "fd full qb"; h.textContent = X.qh; bx.appendChild(h);
      QT.lines.forEach(function (l) { var i = d.createElement("li"), a = d.createElement("span"), b = d.createElement("span"); a.textContent = l[0]; b.textContent = l[1]; i.appendChild(a); i.appendChild(b); ul.appendChild(i); });
      bx.appendChild(ul); if (QT.total) { var t = d.createElement("p"); t.className = "qt"; t.textContent = X.qe + ": " + QT.total + (QT.month ? " + " + QT.month : ""); bx.appendChild(t); }
      rm.type = "button"; rm.className = "tb"; rm.textContent = X.qr; bx.appendChild(rm); f.querySelector(".fg").insertBefore(bx, f.querySelector(".fg").firstChild);
      REQ = REQ.filter(function (n) { return n !== "message"; }); el.message.required = false; el.message.maxLength = 2200; lb.firstChild.nodeValue = X.qm;
      if (!el.country.value && !QT.np) { el.country.value = QT.c; budget(); }
      rm.addEventListener("click", function () { QT = null; bx.remove(); REQ = ["solution", "message", "name", "email", "country", "consent"]; el.message.required = true; lb.firstChild.nodeValue = was; put("sessionStorage", "dason-quote", null); el.message.focus(); });
    })();
    REQ.forEach(function (n) { el[n].addEventListener(el[n].tagName === "SELECT" || n === "consent" ? "change" : "input", function () { if (el[n].getAttribute("aria-invalid")) check(n); }); });
    f.addEventListener("submit", function (e) {
      e.preventDefault(); if (el.website.value) return;
      var fail = REQ.filter(function (n) { return !check(n); });
      if (fail.length) { sum.textContent = T.fix; sum.hidden = false; el[fail[0]].focus(); return; }
      sum.hidden = true;
      var so = el.solution.selectedOptions[0], b = $("button[type=submit]", f), lb0 = b.textContent, org = origin() || get("sessionStorage", "dason-utm") || "";
      var data = { name: el.name.value.trim(), company: el.company.value.trim(), email: el.email.value.trim(), country: el.country.value, need: so.getAttribute("data-front"), message: "Solução: " + so.getAttribute("data-pt") + (el.budget.value ? "\nFaixa de investimento: " + el.budget.value : "") + (org ? "\nOrigem: " + org : "") + (QT ? "\n\n" + QT.text : "") + "\n\n" + el.message.value.trim(), lang: lang, reply_language: lang, source: "diagnostic", page: location.pathname, consent: "Política de Privacidade lida em " + new Date().toISOString(), website: "" };
      b.disabled = true; b.textContent = T.sending;
      track("form_submit", { form: "contact", service: so.value });
      var A = W.DASON, p = CFG.preview ? new Promise(function (r) { setTimeout(function () { r({ ok: true }); }, 700); }) : (A && A.submitLead ? A.submitLead(data, $(".fts", f)) : fetch("https://formspree.io/f/xeagleya", { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) }).then(function (r) { if (!r.ok) throw 0; return { ok: true }; }));
      p.then(function (r) { if (!r || r.ok === false) throw 0; put("sessionStorage", "dason-quote", null); put("sessionStorage", "dason-lead", JSON.stringify({ s: so.value, t: Date.now() })); location.href = f.getAttribute("data-ok"); })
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
