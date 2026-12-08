/* DASON FX: camada interativa do site. Rede neural de fundo, brilho que segue o cursor, títulos que se decodificam,
   progresso de leitura, botões magnéticos, simulação ao vivo no topo da home, paleta de comandos (Ctrl/⌘ K),
   status real dos sistemas e convite discreto para o Instagram. Respeita "reduzir movimento". Textos em EN, PT, ES. */
(function () {
  "use strict";
  if (window.DASONFX) return;
  var doc = document.documentElement;
  var lang = (doc.lang || "pt").slice(0, 2), I = lang === "en" ? 0 : (lang === "es" ? 2 : 1);
  var RM = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var FINE = window.matchMedia && matchMedia("(hover: hover) and (pointer: fine)").matches;
  var PAGE = (location.pathname.split("/").pop() || "index.html").replace(".html", "") || "index";
  var LEGAL = ["privacy", "terms", "cookies", "legal", "legal-notice", "contracting", "refunds", "intellectual-property", "changes", "ai-use", "payments"].indexOf(PAGE) >= 0;
  function t(a) { return a[I]; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  doc.classList.add("fx");
  var overlayOpen = false;
  window.DASONFX = { overlay: function () { return overlayOpen || !!document.querySelector(".fx-ig:not([hidden])"); } };

  // ---------------------------------------------------------------- 1. rede neural de fundo (canvas)
  (function () {
    var c = document.createElement("canvas"); c.className = "fx-net"; c.setAttribute("aria-hidden", "true");
    var g = document.createElement("div"); g.className = "fx-grid"; g.setAttribute("aria-hidden", "true");
    document.body.prepend(g); document.body.prepend(c);
    var ctx = c.getContext("2d"); if (!ctx) return;
    var W = 0, H = 0, DPR = Math.min(window.devicePixelRatio || 1, 1.5), N = [], P = [], mx = -1e4, my = -1e4, last = 0, run = true;
    function size() {
      W = window.innerWidth; H = window.innerHeight;
      c.width = W * DPR; c.height = H * DPR; c.style.width = W + "px"; c.style.height = H + "px";
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
      var n = Math.max(24, Math.min(78, Math.round(W * H / 21000)));
      N = []; for (var i = 0; i < n; i++) N.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .22, vy: (Math.random() - .5) * .22, r: Math.random() * 1.3 + .6 });
    }
    function frame(ts) {
      if (!run) return;
      requestAnimationFrame(frame);
      if (ts - last < 33) return; last = ts;
      ctx.clearRect(0, 0, W, H);
      var D = 150, i, j, a, b, dx, dy, d;
      for (i = 0; i < N.length; i++) {
        a = N[i]; a.x += a.vx; a.y += a.vy;
        if (a.x < -20) a.x = W + 20; if (a.x > W + 20) a.x = -20; if (a.y < -20) a.y = H + 20; if (a.y > H + 20) a.y = -20;
        dx = mx - a.x; dy = my - a.y; d = Math.sqrt(dx * dx + dy * dy);
        if (d < 180) { a.x += dx * .006; a.y += dy * .006; }
      }
      for (i = 0; i < N.length; i++) {
        a = N[i];
        for (j = i + 1; j < N.length; j++) {
          b = N[j]; dx = a.x - b.x; dy = a.y - b.y; d = dx * dx + dy * dy;
          if (d < D * D) { d = Math.sqrt(d); ctx.strokeStyle = "rgba(237,237,238," + (0.11 * (1 - d / D)).toFixed(3) + ")"; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); }
        }
        dx = mx - a.x; dy = my - a.y; d = Math.sqrt(dx * dx + dy * dy);
        if (d < 200) { ctx.strokeStyle = "rgba(237,237,238," + (0.22 * (1 - d / 200)).toFixed(3) + ")"; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(mx, my); ctx.stroke(); }
        ctx.fillStyle = "rgba(237,237,238," + (d < 200 ? .75 : .38) + ")"; ctx.beginPath(); ctx.arc(a.x, a.y, a.r, 0, 6.283); ctx.fill();
      }
      // pulsos de dados viajando entre nós
      if (P.length < 4 && Math.random() < .05) { var s = N[(Math.random() * N.length) | 0], e = N[(Math.random() * N.length) | 0]; if (s !== e && Math.hypot(s.x - e.x, s.y - e.y) < 260) P.push({ s: s, e: e, k: 0 }); }
      for (i = P.length - 1; i >= 0; i--) {
        var p = P[i]; p.k += .018; if (p.k >= 1) { P.splice(i, 1); continue; }
        var x = p.s.x + (p.e.x - p.s.x) * p.k, y = p.s.y + (p.e.y - p.s.y) * p.k;
        var gr = ctx.createRadialGradient(x, y, 0, x, y, 8); gr.addColorStop(0, "rgba(255,255,255,.9)"); gr.addColorStop(1, "rgba(255,255,255,0)");
        ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(x, y, 8, 0, 6.283); ctx.fill();
      }
    }
    size();
    window.addEventListener("resize", function () { clearTimeout(size.t); size.t = setTimeout(size, 150); });
    if (FINE) window.addEventListener("pointermove", function (e) { mx = e.clientX; my = e.clientY; }, { passive: true });
    document.addEventListener("visibilitychange", function () { run = !document.hidden; if (run && !RM) requestAnimationFrame(frame); });
    if (RM) { run = false; frame(1000); run = false; } else requestAnimationFrame(frame);
  })();

  // ---------------------------------------------------------------- 2. progresso de leitura e cabeçalho
  var bar = document.createElement("div"); bar.className = "fx-prog"; bar.setAttribute("aria-hidden", "true"); document.body.appendChild(bar);
  var header = document.querySelector("body > header");
  function onScroll() {
    var h = doc.scrollHeight - window.innerHeight;
    bar.style.transform = "scaleX(" + (h > 0 ? Math.min(1, window.scrollY / h) : 0) + ")";
    if (header) header.classList.toggle("fx-solid", window.scrollY > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  // ---------------------------------------------------------------- 3. brilho que segue o cursor e inclinação
  var SPOT = ".cells>*,.why>div,a.sol,.band,.panel,.flow,.grid>div,a.card,.story,section.cta,.lab-card,.lab-out,details";
  if (FINE) {
    document.querySelectorAll(SPOT).forEach(function (el) { el.classList.add("fx-spot"); });
    document.addEventListener("pointermove", function (e) {
      var el = e.target.closest && e.target.closest(".fx-spot"); if (!el) return;
      var r = el.getBoundingClientRect();
      el.style.setProperty("--x", ((e.clientX - r.left) / r.width * 100).toFixed(1) + "%");
      el.style.setProperty("--y", ((e.clientY - r.top) / r.height * 100).toFixed(1) + "%");
    }, { passive: true });
    if (!RM) document.querySelectorAll("a.card,.cells>li,.cells>div").forEach(function (el) {
      el.classList.add("fx-tilt");
      el.addEventListener("pointermove", function (e) { var r = el.getBoundingClientRect(); var x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5; el.style.transform = "perspective(700px) rotateX(" + (-y * 4).toFixed(2) + "deg) rotateY(" + (x * 5).toFixed(2) + "deg) translateY(-2px)"; });
      el.addEventListener("pointerleave", function () { el.style.transform = ""; });
    });
    // botões magnéticos
    if (!RM) document.querySelectorAll("a.btn,button.btn").forEach(function (b) {
      b.classList.add("fx-mag");
      b.addEventListener("pointermove", function (e) { var r = b.getBoundingClientRect(); b.style.transform = "translate(" + (((e.clientX - r.left) / r.width - .5) * 6).toFixed(1) + "px," + (((e.clientY - r.top) / r.height - .5) * 6).toFixed(1) + "px)"; });
      b.addEventListener("pointerleave", function () { b.style.transform = ""; });
    });
  }

  // ---------------------------------------------------------------- 4. títulos que se decodificam e entrada suave
  var GLY = "01<>/_#*+=:;ABCDEFGHJKLMNPRSTUVXZ";
  function decode(el) {
    if (el.dataset.fxd) return; el.dataset.fxd = "1";
    var nodes = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
    while (w.nextNode()) { var n = w.currentNode; if (n.nodeValue.trim() && !n.parentElement.closest("[hidden]")) nodes.push({ n: n, v: n.nodeValue }); }
    var total = nodes.reduce(function (s, x) { return s + x.v.length; }, 0); if (!total || total > 140) return;
    var start = performance.now(), dur = Math.min(900, 300 + total * 12);
    el.classList.add("fx-decoding");
    (function step(now) {
      var k = Math.min(1, (now - start) / dur), shown = Math.floor(k * total), idx = 0;
      nodes.forEach(function (x) {
        var out = "";
        for (var i = 0; i < x.v.length; i++, idx++) { var ch = x.v[i]; out += (idx < shown || ch === " " || ch === "\n") ? ch : GLY[(Math.random() * GLY.length) | 0]; }
        x.n.nodeValue = out;
      });
      if (k < 1) requestAnimationFrame(step); else { nodes.forEach(function (x) { x.n.nodeValue = x.v; }); el.classList.remove("fx-decoding"); }
    })(start);
  }
  if ("IntersectionObserver" in window && !RM) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target; io.unobserve(el);
        if (el.classList.contains("fx-rv")) el.classList.add("fx-in");
        if (/^H[12]$/.test(el.tagName)) decode(el);
      });
    }, { rootMargin: "0px 0px -6% 0px" });
    document.querySelectorAll("main h1, main h2").forEach(function (h) { io.observe(h); });
    if (PAGE !== "index") document.querySelectorAll("main .wrap > .grid, main .wrap > details, main .wrap > section.cta, main .wrap > .story, main .wrap > .lab, main .wrap > h2").forEach(function (el) { el.classList.add("fx-rv"); io.observe(el); });
  }

  // ---------------------------------------------------------------- 5. simulação ao vivo no topo da home
  (function () {
    var flow = document.querySelector(".hero .flow"); if (!flow) return;
    var links = flow.querySelectorAll("a"); if (links.length < 5) return;
    var tag = document.createElement("span"); tag.className = "fx-simtag"; tag.innerHTML = '<span class="fx-dot"></span>' + esc(t(["live simulation", "simulação ao vivo", "simulación en vivo"]));
    var h = flow.querySelector("h2"); if (h) h.appendChild(tag);
    var logEl = document.createElement("div"); logEl.className = "fx-flowlog"; logEl.setAttribute("aria-hidden", "true"); flow.appendChild(logEl);
    var SC = [
      [[0, ["Visitor arrives from a Google search", "Visitante chega por uma busca no Google", "Visitante llega desde una búsqueda en Google"]], [1, ["AI answers on WhatsApp and qualifies", "IA responde no WhatsApp e qualifica", "La IA responde en WhatsApp y cualifica"]], [2, ["Lead created in the CRM · high priority", "Lead criado no CRM · prioridade alta", "Lead creado en el CRM · prioridad alta"]], [3, ["Proposal task assigned to the team", "Tarefa de proposta enviada à equipe", "Tarea de propuesta asignada al equipo"]], [4, ["Funnel dashboard updated", "Painel do funil atualizado", "Panel del embudo actualizado"]]],
      [[1, ["Message at 23:40: \"do you open Saturday?\"", "Mensagem às 23h40: \"abrem sábado?\"", "Mensaje a las 23:40: \"¿abrís el sábado?\""]], [1, ["AI replies and books a slot", "IA responde e agenda um horário", "La IA responde y reserva una cita"]], [3, ["Reminder scheduled for the day before", "Lembrete agendado para a véspera", "Recordatorio programado para la víspera"]], [2, ["Customer history saved in the CRM", "Histórico salvo no CRM", "Historial guardado en el CRM"]], [4, ["No-show rate tracked on the dashboard", "Faltas acompanhadas no painel", "Ausencias seguidas en el panel"]]],
      [[0, ["Form sent on the website", "Formulário enviado no site", "Formulario enviado en la web"]], [3, ["Agent reads, classifies and routes", "Agente lê, classifica e encaminha", "El agente lee, clasifica y deriva"]], [2, ["Copilot suggests who to call first", "Copiloto sugere quem chamar primeiro", "El copiloto sugiere a quién llamar primero"]], [3, ["Weekly report builds itself", "Relatório semanal se monta sozinho", "El informe semanal se genera solo"]], [4, ["Numbers in one place", "Números num só lugar", "Números en un solo lugar"]]]
    ];
    var si = 0, step = 0, timer = null, visible = true;
    function now() { var d = new Date(); return ("0" + d.getHours()).slice(-2) + ":" + ("0" + d.getMinutes()).slice(-2) + ":" + ("0" + d.getSeconds()).slice(-2); }
    function tick() {
      var sc = SC[si], ev = sc[step];
      links.forEach(function (a, i) { a.classList.toggle("fx-act", i === ev[0]); });
      var line = document.createElement("p"); line.innerHTML = "<b>" + now() + "</b> " + esc(t(ev[1]));
      logEl.appendChild(line); while (logEl.children.length > 3) logEl.removeChild(logEl.firstChild);
      step++; if (step >= sc.length) { step = 0; si = (si + 1) % SC.length; timer = setTimeout(loop, 2600); return; }
      timer = setTimeout(loop, 1500);
    }
    function loop() { if (visible && !document.hidden) tick(); else timer = setTimeout(loop, 800); }
    if ("IntersectionObserver" in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(flow);
    if (!RM) timer = setTimeout(loop, 900); else { SC[0].slice(0, 3).forEach(function (ev) { var p = document.createElement("p"); p.textContent = t(ev[1]); logEl.appendChild(p); }); }
  })();

  // ---------------------------------------------------------------- 6. paleta de comandos (Ctrl/⌘ K)
  var CMD = [
    ["index.html", ["Home", "Início", "Inicio"], "home"],
    ["index.html#lab", ["DASON Lab: try the AI", "Laboratório DASON: teste a IA", "Laboratorio DASON: prueba la IA"], "lab"],
    ["diagnostic.html", ["Free diagnostic", "Diagnóstico gratuito", "Diagnóstico gratuito"], "go"],
    ["about.html", ["About DASON", "Sobre a DASON", "Sobre DASON"], "go"],
    ["website-design.html", ["Websites", "Sites", "Webs"], "svc"],
    ["landing-pages-online-stores.html", ["Landing pages and online stores", "Landing pages e lojas virtuais", "Páginas de captación y tiendas online"], "svc"],
    ["seo-geo-local-visibility.html", ["SEO, GEO and content", "SEO, GEO e conteúdo", "SEO, GEO y contenido"], "svc"],
    ["brand-content-design.html", ["Brand and content design", "Design de marca e conteúdo", "Diseño de marca y contenido"], "svc"],
    ["video-editing-production.html", ["Video editing", "Edição de vídeos", "Edición de vídeo"], "svc"],
    ["ai-customer-service.html", ["AI customer service", "Atendimento com IA", "Atención con IA"], "svc"],
    ["crm-sales-management.html", ["CRM and AI sales copilot", "CRM e copiloto comercial com IA", "CRM y copiloto comercial con IA"], "svc"],
    ["ai-agents-automation.html", ["Automation and AI agents", "Automação e agentes de IA", "Automatización y agentes de IA"], "svc"],
    ["custom-software.html", ["Custom systems and dashboards", "Sistemas sob medida e painéis", "Sistemas a medida y paneles"], "svc"],
    ["index.html#contact", ["Request a proposal", "Solicitar proposta", "Pedir propuesta"], "go"],
    ["payments.html", ["Payments and currencies", "Pagamentos e moedas", "Pagos y monedas"], "doc"],
    ["ai-use.html", ["Responsible AI", "IA responsável", "IA responsable"], "doc"],
    ["privacy.html", ["Privacy", "Privacidade", "Privacidad"], "doc"],
    ["https://www.instagram.com/dasontech/", ["Instagram @dasontech", "Instagram @dasontech", "Instagram @dasontech"], "ext"]
  ];
  var PT = {
    ph: ["Search the site or ask the AI…", "Busque no site ou pergunte à IA…", "Busca en la web o pregunta a la IA…"],
    ask: ["Ask DASON AI", "Perguntar à IA da DASON", "Preguntar a la IA de DASON"],
    hint: ["↑↓ navigate · Enter open · Esc close", "↑↓ navegar · Enter abrir · Esc fechar", "↑↓ navegar · Enter abrir · Esc cerrar"],
    btn: ["Search", "Buscar", "Buscar"]
  };
  var pal = document.createElement("div"); pal.className = "fx-pal"; pal.hidden = true;
  pal.innerHTML = '<div class="fx-pal-b" role="dialog" aria-modal="true" aria-label="' + esc(t(PT.btn)) + '"><div class="fx-pal-in"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M20 20l-4-4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><input type="text" role="combobox" aria-expanded="true" aria-controls="fx-pal-l" placeholder="' + esc(t(PT.ph)) + '"><kbd>Esc</kbd></div><ul id="fx-pal-l" role="listbox"></ul><p class="fx-pal-h">' + esc(t(PT.hint)) + "</p></div>";
  document.body.appendChild(pal);
  var pin = pal.querySelector("input"), plist = pal.querySelector("ul"), psel = 0, pitems = [];
  function norm(s) { return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function pdraw() {
    var q = norm(pin.value.trim());
    pitems = CMD.filter(function (c) { return !q || norm(t(c[1])).indexOf(q) >= 0 || norm(c[0]).indexOf(q) >= 0; }).slice(0, 8);
    if (window.DASON) pitems.unshift(["#ask", [t(PT.ask) + (q ? ": “" + pin.value.trim() + "”" : ""), t(PT.ask) + (q ? ": “" + pin.value.trim() + "”" : ""), t(PT.ask) + (q ? ": “" + pin.value.trim() + "”" : "")], "ai"]);
    psel = Math.min(psel, pitems.length - 1); if (psel < 0) psel = 0;
    plist.innerHTML = pitems.map(function (c, i) {
      return '<li role="option" aria-selected="' + (i === psel) + '" data-i="' + i + '"><span class="fx-ic fx-ic-' + c[2] + '" aria-hidden="true"></span>' + esc(t(c[1])) + (c[2] === "ai" ? '<em>' + ["AI", "IA", "IA"][I] + '</em>' : "") + "</li>";
    }).join("");
  }
  function pgo(i) {
    var c = pitems[i]; if (!c) return;
    pclose();
    if (c[0] === "#ask") { var q = pin.value.trim(); window.DASON.open(q ? { ask: q } : {}); return; }
    if (c[2] === "ext") { window.open(c[0], "_blank", "noopener"); return; }
    location.href = c[0];
  }
  function popen() { pal.hidden = false; overlayOpen = true; pin.value = ""; psel = 0; pdraw(); setTimeout(function () { pin.focus(); }, 20); }
  function pclose() { pal.hidden = true; overlayOpen = false; }
  pin.addEventListener("input", function () { psel = 0; pdraw(); });
  pin.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { e.preventDefault(); psel = (psel + 1) % pitems.length; pdraw(); }
    else if (e.key === "ArrowUp") { e.preventDefault(); psel = (psel - 1 + pitems.length) % pitems.length; pdraw(); }
    else if (e.key === "Enter") { e.preventDefault(); pgo(psel); }
  });
  plist.addEventListener("click", function (e) { var li = e.target.closest("li"); if (li) pgo(+li.dataset.i); });
  pal.addEventListener("mousedown", function (e) { if (e.target === pal) pclose(); });
  document.addEventListener("keydown", function (e) {
    if ((e.metaKey || e.ctrlKey) && (e.key === "k" || e.key === "K")) { e.preventDefault(); pal.hidden ? popen() : pclose(); }
    else if (e.key === "Escape" && !pal.hidden) pclose();
  });
  // (09/12/2026) sem botão no cabeçalho: a busca fica só no atalho Ctrl/⌘ K

  // ---------------------------------------------------------------- 7. status real dos sistemas (rodapé)
  (function () {
    var f = document.querySelector("footer .wrap"); var cfg = window.DASON_CFG || {};
    if (!f || !cfg.api || !window.fetch) return;
    var st = document.createElement("p"); st.className = "fx-status"; st.hidden = true; f.appendChild(st);
    fetch(cfg.api + "/api/health", { cache: "no-store" }).then(function (r) { return r.json(); }).then(function (j) {
      if (!j || !j.ok) return;
      st.innerHTML = '<i aria-hidden="true"></i>' + esc(t(["Systems operating · DASON AI online", "Sistemas operando · IA da DASON online", "Sistemas operando · IA de DASON en línea"])) + (j.turnstile ? "" : "");
      if (j.turnstile) st.hidden = false;
    }).catch(function () {});
  })();

  // ---------------------------------------------------------------- 8. Instagram: convite discreto
  (function () {
    if (LEGAL || PAGE === "diagnostic") return;
    var KEY = "dason-ig", until = +(store(KEY) || 0);
    if (until > Date.now()) return;
    var IG = {
      eye: ["Follow DASON", "Acompanhe a DASON", "Sigue a DASON"],
      h: ["AI and automation, applied to real businesses.", "IA e automação aplicadas a negócios de verdade.", "IA y automatización aplicadas a negocios reales."],
      p: ["Behind the scenes of what we build, short ideas you can use and the technology that keeps companies running. On Instagram.", "Bastidores do que construímos, ideias curtas que você pode aplicar e a tecnologia que mantém empresas rodando. No Instagram.", "Lo que construimos por dentro, ideas breves que puedes aplicar y la tecnología que mantiene empresas en marcha. En Instagram."],
      cta: ["Follow @dasontech", "Seguir @dasontech", "Seguir a @dasontech"], no: ["Not now", "Agora não", "Ahora no"], close: ["Close", "Fechar", "Cerrar"]
    };
    var box = document.createElement("aside"); box.className = "fx-ig"; box.hidden = true; box.setAttribute("aria-label", "Instagram @dasontech");
    box.innerHTML = '<button type="button" class="fx-ig-x" aria-label="' + esc(t(IG.close)) + '"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>' +
      '<div class="fx-ig-top"><span class="fx-ig-av"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M0,0 H48 A50,50 0 0 1 48,100 H0 Z M24,24 V76 H46 A26,26 0 0 0 46,24 Z" fill="#09090A" fill-rule="evenodd"/><rect x="34" y="38" width="16" height="24" fill="#6E6E75"/></svg></span><div><small>' + esc(t(IG.eye)) + '</small><b>@dasontech</b></div><svg class="fx-ig-logo" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/></svg></div>' +
      '<p class="fx-ig-h">' + esc(t(IG.h)) + '</p><p class="fx-ig-p">' + esc(t(IG.p)) + '</p>' +
      '<div class="fx-ig-row"><a class="fx-ig-go" href="https://www.instagram.com/dasontech/" target="_blank" rel="noopener">' + esc(t(IG.cta)) + ' <span aria-hidden="true">↗</span></a><button type="button" class="fx-ig-no">' + esc(t(IG.no)) + "</button></div>";
    document.body.appendChild(box);
    var shown = false, armed = false;
    function hide(days) { box.classList.add("fx-out"); setTimeout(function () { box.hidden = true; box.classList.remove("fx-out"); }, 350); store(KEY, String(Date.now() + days * 864e5)); }
    function show() {
      if (shown || !armed) return;
      if (overlayOpen || (window.DASON && window.DASON.isOpen()) || document.querySelector(".dx-nudge:not([hidden])") || formBusy()) { setTimeout(show, 6000); return; }
      shown = true; box.hidden = false;
      if (window.DASON) window.DASON.count("instagram-invite-shown");
    }
    box.querySelector(".fx-ig-x").addEventListener("click", function () { hide(14); });
    box.querySelector(".fx-ig-no").addEventListener("click", function () { hide(14); });
    box.querySelector(".fx-ig-go").addEventListener("click", function () { if (window.DASON) window.DASON.count("instagram-invite-click"); hide(60); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !box.hidden) hide(14); });
    // (09/12/2026) só depois de interesse real: usou o Laboratório, ou 75 s na página com boa parte lida
    function formBusy() {
      var c = document.getElementById("contact"), a = document.activeElement;
      if (a && a.closest && a.closest("form, .dx-panel")) return true;
      if (!c) return false; var r = c.getBoundingClientRect(); return r.top < window.innerHeight && r.bottom > 0;
    }
    var read = false;
    function onS() { var h = doc.scrollHeight - window.innerHeight; if (h > 0 && window.scrollY / h > .5) { read = true; window.removeEventListener("scroll", onS); if (armed) show(); } }
    window.addEventListener("scroll", onS, { passive: true });
    document.addEventListener("dason-lab-run", function () { setTimeout(function () { armed = true; show(); }, 8000); });
    setTimeout(function () { armed = true; if (read) show(); }, 75000);
  })();
})();
