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
    if (CFG.ga4 && !consent) setTimeout(function () { if (!consent && box.hidden) ckShow(false); }, H.classList.contains("intro-on") ? 4800 : 900);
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
    setTimeout(endI, 4900);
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
  var heroP = 0, hero = $(".hero"), orb = $(".orb"), steps = $(".steps"), sli = steps ? $$("li", steps) : [], top = $(".top"), bar = $(".bar"), fin = $(".fin"), mob = $$(".shot .mob"), ctas = $$("main .btn.mag"), tk = false;
  function upd() {
    tk = false;
    var y = W.scrollY, vh = innerHeight, dark = false, i, r;
    for (i = 0; i < zones.length; i++) { r = zones[i].getBoundingClientRect(); if (r.top <= 36 && r.bottom > 36) dark = zones[i].getAttribute("data-th") === "d"; }
    if (hero && !RM) {
      var p = clamp(y / (hero.offsetHeight - vh), 0, 1), e = p * p * (3 - 2 * p);
      orb.style.setProperty("--os", (1 + e * (innerWidth < 821 ? 3.4 : 2.7)).toFixed(3));
      heroP = p; if (H3) H3.state.p = clamp((p - .03) / .85, 0, 1); if (hero && innerWidth > 820) { var lp = clamp((p - .05) / .3, 0, 1); hero.style.setProperty('--lp', lp.toFixed(2)); }
      if (y < hero.offsetHeight - 40) dark = p > .62;
    }
    if (mn && mn.classList.contains("open")) dark = true;
    if (hd) hd.classList.toggle("solid", y > 24);
    if (steps) { r = steps.getBoundingClientRect(); var q = clamp((vh * .62 - r.top) / r.height, 0, 1); if (RM) q = 1; steps.style.setProperty("--p", q.toFixed(3)); sli.forEach(function (l) { l.classList.toggle("on", RM || l.getBoundingClientRect().top < vh * .62); }); }
    if (fin && !RM) { r = fin.getBoundingClientRect(); fin.style.setProperty("--fp", clamp((vh - r.top) / vh, 0, 1).toFixed(3)); }
    if (!RM) mob.forEach(function (m) { r = m.parentNode.getBoundingClientRect(); if (r.bottom > 0 && r.top < vh) m._py = (r.top + r.height / 2 - vh / 2) / vh * (innerWidth < 821 ? -23 : -46); if (m._mv) m._mv(); });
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
  /* ---------- 3D em tempo real (3d.js carrega depois da página; sem placa gráfica, fica a imagem com inclinação) ---------- */
  var scn = $(".scene"), stage = $(".stage"), layN = 0, H3 = null, N3 = null, needI = 0, D3 = null;
  function load3d(f) {
    if (W.DASON3D) return f(); if (D3) { D3.push(f); return; } D3 = [f];
    var me = $('script[src*="site.js"]').getAttribute("src"), x = d.createElement("script"); x.src = me.replace("site.js", "3d.js"); x.onload = function () { D3.forEach(function (g) { g(); }); }; d.head.appendChild(x);
  }
  function in3d(el, m, mk) {
    var api = null, v = false, asked = false, base = $("img", el).getAttribute("src").replace(/[^/]+$/, "");
    function ask() { if (asked) return; asked = true; load3d(function () { try { api = mk(base, function () { return v; }); api.vis(v); } catch (e) { flat(el); } }); }
    new IntersectionObserver(function (es) { v = es[es.length - 1].isIntersecting; if (api) api.vis(v); }, { rootMargin: "120px 0px" }).observe(el);
    new IntersectionObserver(function (es, o) { if (es.some(function (x) { return x.isIntersecting; })) { o.disconnect(); if (d.readyState === "complete") setTimeout(ask, 60); else W.addEventListener("load", function () { setTimeout(ask, 150); }); } }, { rootMargin: m }).observe(el);
  }
  function flat(el) { if (!FINE || RM) return; el.classList.add("flat"); W.addEventListener("pointermove", function (e) { var b = el.getBoundingClientRect(); el.style.setProperty("--ry", clamp((e.clientX - b.left - b.width / 2) / innerWidth * 2, -1, 1) * 13 + "deg"); el.style.setProperty("--rx", clamp((e.clientY - b.top - b.height / 2) / innerHeight * 2, -1, 1) * -10 + "deg"); }, { passive: true }); }
  if (scn) in3d(scn, "0px", function (base, vis) {
    var q = $(".seq", scn), rg = $(".ring", scn);
    return H3 = W.DASON3D.start({ host: q, base: base, kind: "h", vis: vis, after: function (s) { rg.style.left = s.hx * 100 + "%"; rg.style.top = s.hy * 100 + "%"; } });
  });
  if (stage) in3d(stage, "700px 0px", function (base, vis) { return N3 = W.DASON3D.start({ host: stage, base: base, kind: "n", first: needI, vis: vis }); });
  var lay = $$(".layers button"), layT = $(".layers p"), layU = false;
  function story(k) { layN = k; if (H3) { H3.state.layer = k; H3.dirty(); } lay.forEach(function (b, i) { b.setAttribute("aria-pressed", String(i === k)); }); layT.textContent = lay[k].getAttribute("data-t"); }
  if (lay.length) {
    lay.forEach(function (b, k) { var f = function () { layU = true; story(k); }; b.addEventListener("click", f); if (FINE) b.addEventListener("mouseenter", f); });
    if (!RM) setInterval(function () { if (!layU && !d.hidden && W.scrollY < innerHeight * .8) story((layN + 1) % 4); }, 3400);
  }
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
  var nt = $(".need-t"), stg = $$(".stage .seq");
  if (nt) tabs(nt, function (i, b) {
    stg.forEach(function (x, k) { x.classList.toggle("gone", x.classList.contains("cur-s") && k !== i); x.classList.toggle("cur-s", k === i); });
    if (i !== needI) { needI = i; if (N3) N3.show(i); }
    track("need_selected", { need: b.getAttribute("data-need") });
  });
  var sct = $(".sct-t"); if (sct) tabs(sct, function (i, b) { track("sector_selected", { sector: b.getAttribute("data-sect") }); });
  $$(".tabs").forEach(function (t) { var s = tabs(t, function (i, b) { var p = d.getElementById(b.getAttribute("aria-controls")); start(p); }); var m = /^#demo-(\w+)/.exec(location.hash); if (m) $$("button", t).forEach(function (b, i) { if (b.getAttribute("aria-controls") === "d-" + m[1]) s(i); }); });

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
    var sg = (TXT.seg || {})[q.get("seg")]; if (sg && !el.company.value) el.company.value = sg;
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
