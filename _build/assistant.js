/* Assistente DASON v3 (visual editorial, 18/12/2026; sem contagem de visitas e sem sugestão proativa): atendimento por IA (Cloudflare Workers AI), com respostas em tempo real.
   Também expõe window.DASON (sessão, API, pedidos) para o laboratório e a paleta de comandos. Textos em EN, PT, ES. */
(function () {
  "use strict";
  if (window.DASON) return;
  var lang = (document.documentElement.lang || "pt").slice(0, 2);
  var I = lang === "en" ? 0 : (lang === "es" ? 2 : 1);
  var CFG = window.DASON_CFG || {};
  var EP = "https://formspree.io/f/xeagleya";
  var KEY = "dason-ai";
  var REDUCED = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function t(a) { return a[I]; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function count(n) { if (window.DASON_TRACK) window.DASON_TRACK(n.replace(/-/g, "_")); }

  var PAGE = (location.pathname.split("/").pop() || "index.html").replace(".html", "") || "index";
  var SVC = {
    "website-design": ["Websites, landing pages and online stores", "Sites, landing pages e lojas virtuais", "Sitios web, landing pages y tiendas online"],
    "seo-geo-local-visibility": ["SEO, GEO and Google Business Profile", "SEO, GEO e Perfil da Empresa no Google", "SEO, GEO y Perfil de Empresa en Google"],
    "crm-sales-management": ["CRM and sales copilot", "CRM e copiloto comercial", "CRM y copiloto comercial"],
    "ai-agents-automation": ["Automations and AI agents", "Automações e agentes de IA", "Automatizaciones y agentes de IA"],
    "custom-software": ["Systems, integrations and dashboards", "Sistemas, integrações e painéis", "Sistemas, integraciones y paneles"]
  };
  var NEED = { "website-design": "Presença", "seo-geo-local-visibility": "Presença", "crm-sales-management": "Vendas", "ai-agents-automation": "Operação", "custom-software": "Operação" };
  var FILES = Object.keys(SVC).concat(["index", "solutions", "calculator", "landing-pages", "online-stores", "projects", "how-we-work", "sales-copilot", "about", "contact", "diagnostic", "payments", "contracting", "changes", "refunds", "privacy", "ai-use", "cookies", "terms", "legal", "legal-notice", "intellectual-property"]);

  var TX = {
    name: ["DASON Assistant", "Assistente DASON", "Asistente DASON"],
    status: ["AI · online now", "IA · online agora", "IA · en línea ahora"],
    fab: ["Ask DASON AI", "Pergunte à IA da DASON", "Pregunta a la IA de DASON"],
    fab_s: ["AI", "IA", "IA"],
    close: ["Close", "Fechar", "Cerrar"],
    reset: ["New conversation", "Nova conversa", "Nueva conversación"],
    hello: ["Hi, I'm the DASON Assistant, DASON's artificial intelligence. Tell me about your business or the challenge you want to solve, and I'll show you how technology, AI and automation can help.",
      "Olá, sou o Assistente DASON, a inteligência artificial da DASON. Me conte sobre o seu negócio ou o desafio que você quer resolver, e eu mostro como tecnologia, IA e automação podem ajudar.",
      "Hola, soy el Asistente DASON, la inteligencia artificial de DASON. Cuéntame sobre tu negocio o el reto que quieres resolver y te muestro cómo la tecnología, la IA y la automatización pueden ayudar."],
    ctx: ["You're on **%s**. Want to see how it would work in your company?", "Você está em **%s**. Quer ver como funcionaria na sua empresa?", "Estás en **%s**. ¿Quieres ver cómo funcionaría en tu empresa?"],
    ph: ["Ask about your business…", "Pergunte sobre o seu negócio…", "Pregunta sobre tu negocio…"],
    send: ["Send", "Enviar", "Enviar"],
    disc: ["You're talking to an AI. It can make mistakes; the team confirms everything in writing.", "Você está conversando com uma IA. Ela pode errar; a equipe confirma tudo por escrito.", "Estás hablando con una IA. Puede equivocarse; el equipo confirma todo por escrito."],
    priv: ["Responsible AI", "IA responsável", "IA responsable"],
    lead: ["Send to the DASON team", "Enviar para a equipe DASON", "Enviar al equipo de DASON"],
    talk: ["Talk to the team", "Falar com a equipe", "Hablar con el equipo"],
    busy: ["I'm handling a lot of conversations right now and couldn't answer this one. Leave your contact and the DASON team will reply in writing by email.",
      "Estou com muitas conversas agora e não consegui responder esta. Deixe seu contato e a equipe da DASON responde por escrito, por e-mail.",
      "Estoy atendiendo muchas conversaciones ahora y no pude responder esta. Deja tu contacto y el equipo de DASON responde por escrito, por email."],
    limit: ["We've covered a lot. To go further, the team can continue with you directly.", "Já conversamos bastante. Para avançar, a equipe pode continuar com você diretamente.", "Ya hemos hablado bastante. Para avanzar, el equipo puede seguir contigo directamente."],
    f_intro: ["I'll send this conversation to the team, who will reply in writing by email. Sending a request starts no service and costs nothing.",
      "Vou enviar esta conversa para a equipe, que responde por escrito, por e-mail. Enviar o pedido não inicia nenhum serviço e não tem custo.",
      "Enviaré esta conversación al equipo, que responde por escrito, por email. Enviar la solicitud no inicia ningún servicio y no tiene coste."],
    f_name: ["Name", "Nome", "Nombre"], f_email: ["Email", "E-mail", "Email"], f_co: ["Company (optional)", "Empresa (opcional)", "Empresa (opcional)"],
    f_ck: ["I have read the <a href=\"privacy.html\">Privacy Policy</a> and agree that DASON uses these details and this conversation to answer my request.",
      "Li a <a href=\"privacy.html\">Política de Privacidade</a> e concordo que a DASON use estes dados e esta conversa para responder ao meu pedido.",
      "He leído la <a href=\"privacy.html\">Política de privacidad</a> y acepto que DASON use estos datos y esta conversación para responder a mi solicitud."],
    f_send: ["Send request", "Enviar pedido", "Enviar solicitud"],
    f_err: ["Please fill in name, a valid email and tick the box.", "Preencha nome, um e-mail válido e marque a caixa.", "Rellena nombre, un email válido y marca la casilla."],
    f_fail: ["It couldn't be sent right now. Try again, or write to contato@dasontech.dev.", "Não foi possível enviar agora. Tente de novo, ou escreva para contato@dasontech.dev.", "No se pudo enviar ahora. Inténtalo de nuevo o escribe a contato@dasontech.dev."],
    done: ["Done. Here is what our automation just did:", "Pronto. Veja o que a nossa automação acabou de fazer:", "Listo. Mira lo que nuestra automatización acaba de hacer:"],
    s_crm: ["Request recorded in DASON's CRM", "Pedido registrado no CRM da DASON", "Solicitud registrada en el CRM de DASON"],
    s_pri: ["Priority calculated", "Prioridade calculada", "Prioridad calculada"],
    s_brief: ["Summary written by AI for the team", "Resumo escrito por IA para a equipe", "Resumen escrito por IA para el equipo"],
    s_team: ["Team notified", "Equipe avisada", "Equipo avisado"],
    s_mail: ["Confirmation sent to your email", "Confirmação enviada para o seu e-mail", "Confirmación enviada a tu email"],
    s_next: ["Written reply by email", "Resposta por escrito, por e-mail", "Respuesta por escrito, por email"],
    behind: ["Everything you just saw (conversation, CRM record, prioritisation and emails) is the same kind of system DASON builds for clients.", "Tudo o que você acabou de ver (conversa, registro no CRM, priorização e e-mails) é o mesmo tipo de sistema que a DASON constrói para clientes.", "Todo lo que acabas de ver (conversación, registro en el CRM, priorización y emails) es el mismo tipo de sistema que DASON construye para clientes."],
    pri: { "alta": ["high", "alta", "alta"], "média": ["medium", "média", "media"], "normal": ["normal", "normal", "normal"] },
    verify: ["Quick security check", "Verificação rápida de segurança", "Verificación rápida de seguridad"],
    nudge_home: ["Want to see how AI would work in your business? Ask me.", "Quer ver como a IA funcionaria no seu negócio? Pergunte para mim.", "¿Quieres ver cómo funcionaría la IA en tu negocio? Pregúntame."],
    nudge_svc: ["Questions about %s? I can explain it for your business.", "Dúvidas sobre %s? Eu explico para o seu negócio.", "¿Dudas sobre %s? Te lo explico para tu negocio."]
  };
  var SUG = {
    index: [["What could AI automate in my business?", "O que a IA poderia automatizar no meu negócio?", "¿Qué podría automatizar la IA en mi negocio?"],
      ["I lose customers who message after hours", "Perco clientes que mandam mensagem fora do horário", "Pierdo clientes que escriben fuera de horario"],
      ["How does working with DASON start?", "Como começa um projeto com a DASON?", "¿Cómo empieza un proyecto con DASON?"],
      ["My tools don't talk to each other", "Minhas ferramentas não conversam entre si", "Mis herramientas no se comunican entre sí"]],
    svc: [["How would this work in my company?", "Como isso funcionaria na minha empresa?", "¿Cómo funcionaría esto en mi empresa?"],
      ["What do you need from me to start?", "O que vocês precisam de mim para começar?", "¿Qué necesitáis de mí para empezar?"],
      ["What else does this connect with?", "Com o que mais isso se conecta?", "¿Con qué más se conecta esto?"]],
    other: [["Which DASON solution fits my business?", "Qual solução da DASON combina com o meu negócio?", "¿Qué solución de DASON encaja con mi negocio?"],
      ["How do payment and contract work?", "Como funcionam pagamento e contrato?", "¿Cómo funcionan el pago y el contrato?"],
      ["Do you work with companies in Portugal?", "Vocês atendem empresas em Portugal?", "¿Trabajáis con empresas en Portugal?"]]
  };

  var LOGO = '<span class="dx-mono" aria-hidden="true"><svg viewBox="0 0 40 40" aria-hidden="true"><path fill="currentColor" d="M12.51 30Q12.12 30 12.12 29.72Q12.12 29.42 12.68 29.33L13.24 29.25Q13.85 29.17 14.08 28.96Q14.32 28.75 14.43 28.17L18.21 11.83Q18.35 11.25 18.21 11.06Q18.07 10.86 17.51 10.75L16.96 10.64Q16.6 10.56 16.6 10.33Q16.6 10 17.1 10H22.68Q25.07 10 26.47 11.76Q27.88 13.53 27.88 17Q27.88 19.56 27.07 21.9Q26.26 24.25 24.9 26.07Q23.54 27.89 21.81 28.94Q20.07 30 18.18 30ZM18.32 29.28Q19.9 29.28 21.29 28.11Q22.68 26.94 23.74 24.93Q24.79 22.92 25.39 20.39Q25.99 17.86 25.99 15.17Q25.99 12.94 25.07 11.83Q24.15 10.72 22.51 10.72Q20.43 10.72 19.96 12.75L16.62 27.25Q16.38 28.36 16.83 28.82Q17.29 29.28 18.32 29.28Z"/></svg></span>';
  var CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7.5" fill="none" stroke="currentColor" opacity=".35"/><path d="M4.5 8.2l2.3 2.3 4.7-5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>';
  var ICON = {
    send: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    x: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    reset: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.3-5.6M4 4v4h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    team: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16v10H8l-4 4z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>'
  };

  // ---------------------------------------------------------------- estado (só nesta aba, apagado ao fechar)
  var S = { msgs: [], open: false, tok: "", tokExp: 0, nudged: false, leads: 0, ctxShown: false };
  try { var raw = sessionStorage.getItem(KEY); if (raw) { var o = JSON.parse(raw); if (o && o.msgs) S = Object.assign(S, o); } } catch (e) {}
  function save() { try { sessionStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  // uma pergunta que ficou sem resposta (página recarregada no meio) não deve reaparecer
  while (S.msgs.length && S.msgs[S.msgs.length - 1].role === "user") S.msgs.pop();

  // ---------------------------------------------------------------- núcleo: sessão, API, pedidos
  var tsLoading = null;
  function loadTS() {
    if (window.turnstile) return Promise.resolve();
    if (tsLoading) return tsLoading;
    tsLoading = new Promise(function (res, rej) {
      var s = document.createElement("script");
      s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit"; s.async = true;
      s.onload = function () { res(); }; s.onerror = function () { tsLoading = null; rej(new Error("ts")); };
      document.head.appendChild(s);
    });
    return tsLoading;
  }
  function turnstile(box) {
    return loadTS().then(function () {
      return new Promise(function (res, rej) {
        var host = box || document.body;
        var el = document.createElement("div"); el.className = "dx-tsw";
        host.appendChild(el);
        var done = false;
        window.turnstile.render(el, {
          sitekey: CFG.sitekey, appearance: "interaction-only", theme: "light", language: ["en", "pt-br", "es"][I],
          callback: function (tk) { if (done) return; done = true; setTimeout(function () { el.remove(); }, 300); res(tk); },
          "error-callback": function () { if (done) return; done = true; el.remove(); rej(new Error("ts")); },
          "expired-callback": function () {}
        });
      });
    });
  }
  function api(path, body) {
    if (!CFG.api) return Promise.reject(new Error("noapi"));
    return fetch(CFG.api + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { j.__status = r.status; return j; }); });
  }
  var sessP = null;
  function session(box) {
    if (S.tok && S.tokExp > Date.now()) return Promise.resolve(S.tok);
    if (!CFG.api || !CFG.sitekey) return Promise.reject(new Error("noapi"));
    if (sessP) return sessP;
    var tsP = turnstile(box);
    var timeout = new Promise(function (res, rej) { setTimeout(function () { rej(new Error("ts-timeout")); }, 15000); });
    sessP = Promise.race([tsP, timeout]).then(function (tk) { return api("/api/session", { turnstile: tk }); }).then(function (j) {
      sessP = null;
      if (!j.token) throw new Error("session");
      S.tok = j.token; S.tokExp = Date.now() + 110 * 60 * 1000; save(); return S.tok;
    }, function (e) { sessP = null; throw e; });
    return sessP;
  }
  function withSession(box, fn) {
    return session(box).then(function (tok) {
      return fn(tok).then(function (j) {
        if (j && j.__status === 401) { S.tok = ""; save(); return session(box).then(fn); }
        return j;
      });
    });
  }
  function fsPost(d) {
    var x = {}; for (var k in d) if (k !== "token") x[k] = d[k];
    if (!x._subject) x._subject = "DASON | Pedido: " + x.name;
    return fetch(EP, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(x) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (j) { if (j && (j.ok === false || j.error)) throw 0; return { ok: true }; });
  }
  // envio pelo servidor próprio; se ele falhar, ou se o e-mail para a equipe não sair, o pedido também vai pelo Formspree
  function submitLead(d, box) {
    // a verificação tem até 7 s; depois disso o pedido segue pelo Formspree e o visitante não fica esperando
    var late = false, wait = new Promise(function (res, rej) { setTimeout(function () { if (!S.tok) { late = true; rej(new Error("ts-timeout")); } }, 7000); });
    return Promise.race([withSession(box, function (tok) { if (late) return new Promise(function () {}); d.token = tok; return api("/api/lead", d); }), wait])
      .then(function (j) {
        if (!j.ok) throw new Error("lead");
        if (!j.mail_team) { var c = {}; for (var k in d) c[k] = d[k]; c.message = (d.message || "") + "\n\nID no CRM: " + j.id; fsPost(c).catch(function () {}); }
        return j;
      })
      .catch(function () { return fsPost(d); });
  }
  function demo(task, input, box) {
    return withSession(box, function (tok) { return api("/api/demo", { token: tok, task: task, input: input, lang: lang }); });
  }

  // ---------------------------------------------------------------- texto: markdown simples e seguro
  function md(src) {
    var s = esc(src.replace(/\[\[pedido\]\]/gi, "").trim());
    s = s.replace(/\*\*([^*\n]+)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/\[([^\]\n]{1,80})\]\(([^)\s]{1,120})\)/g, function (m, label, href) {
      var h = href.replace(/^https?:\/\/dasontech\.dev\/(?:(?:en|es|pt)\/)?/, "").replace(/^\.?\//, "");
      var file = h.split("#")[0].replace(".html", "");
      if (/^mailto:contato@dasontech\.dev$/.test(href)) return '<a href="' + href + '">' + label + "</a>";
      if (FILES.indexOf(file || "index") < 0) return label;
      return '<a class="dx-link" href="' + h + '">' + label + ' <span aria-hidden="true">→</span></a>';
    });
    var out = [], list = null;
    s.split(/\n/).forEach(function (line) {
      var m = line.match(/^\s*(?:[-*•]|\d+[.)])\s+(.*)$/);
      if (m) { if (!list) { list = []; } list.push("<li>" + m[1] + "</li>"); return; }
      if (list) { out.push("<ul>" + list.join("") + "</ul>"); list = null; }
      if (line.trim() === "") out.push("");
      else out.push(line);
    });
    if (list) out.push("<ul>" + list.join("") + "</ul>");
    var html = "", para = [];
    out.forEach(function (x) {
      if (x === "" || x.indexOf("<ul>") === 0) { if (para.length) { html += "<p>" + para.join("<br>") + "</p>"; para = []; } if (x) html += x; }
      else para.push(x);
    });
    if (para.length) html += "<p>" + para.join("<br>") + "</p>";
    return html;
  }

  // ---------------------------------------------------------------- interface
  var root = document.createElement("div"); root.className = "dx";
  root.innerHTML =
    '<button type="button" class="dx-fab" aria-haspopup="dialog" aria-expanded="false" aria-label="' + esc(t(TX.fab)) + '">' + LOGO + '<span class="dx-fl">' + esc(t(TX.fab)) + '</span><span class="dx-fs">' + esc(t(TX.fab_s)) + "</span></button>" +
    '<div class="dx-nudge" hidden><button type="button" class="dx-nx" aria-label="' + esc(t(TX.close)) + '">' + ICON.x + '</button><button type="button" class="dx-nt"></button></div>' +
    '<section class="dx-panel" role="dialog" aria-modal="false" aria-label="' + esc(t(TX.name)) + '" hidden>' +
    '<header class="dx-head"><span class="dx-av">' + LOGO + '</span><div class="dx-ti"><b>' + esc(t(TX.name)) + '</b><small><i class="dx-live" aria-hidden="true"></i>' + esc(t(TX.status)) + "</small></div>" +
    '<button type="button" class="dx-ib dx-team" title="' + esc(t(TX.talk)) + '" aria-label="' + esc(t(TX.talk)) + '">' + ICON.team + "</button>" +
    '<button type="button" class="dx-ib dx-reset" title="' + esc(t(TX.reset)) + '" aria-label="' + esc(t(TX.reset)) + '">' + ICON.reset + "</button>" +
    '<button type="button" class="dx-ib dx-x" aria-label="' + esc(t(TX.close)) + '">' + ICON.x + "</button></header>" +
    '<div class="dx-log" aria-live="polite"></div>' +
    '<div class="dx-sug"></div>' +
    '<form class="dx-in" autocomplete="off"><textarea rows="1" maxlength="900" placeholder="' + esc(t(TX.ph)) + '" aria-label="' + esc(t(TX.ph)) + '"></textarea><button type="submit" aria-label="' + esc(t(TX.send)) + '">' + ICON.send + "</button></form>" +
    '<p class="dx-foot">' + esc(t(TX.disc)) + ' <a href="ai-use.html">' + esc(t(TX.priv)) + "</a></p></section>";
  document.body.appendChild(root);
  var fab = root.querySelector(".dx-fab"), panel = root.querySelector(".dx-panel"), log = root.querySelector(".dx-log");
  var sug = root.querySelector(".dx-sug"), form = root.querySelector(".dx-in"), ta = form.querySelector("textarea"), sendBtn = form.querySelector("button");
  var nudge = root.querySelector(".dx-nudge");
  var busy = false;

  function scrollEnd() { log.scrollTop = log.scrollHeight; }
  function bubble(role, html, cls) {
    var d = document.createElement("div"); d.className = "dx-m " + (role === "user" ? "u" : "b") + (cls ? " " + cls : "");
    d.innerHTML = html; log.appendChild(d); scrollEnd(); return d;
  }
  function svcName() { return SVC[PAGE] ? t(SVC[PAGE]) : ""; }
  function greet() {
    var g = t(TX.hello);
    if (SVC[PAGE]) g += "\n\n" + t(TX.ctx).replace("%s", svcName());
    return g;
  }
  function render() {
    log.innerHTML = "";
    bubble("assistant", md(greet()));
    S.msgs.forEach(function (m) {
      var d = bubble(m.role, m.role === "user" ? "<p>" + esc(m.content) + "</p>" : md(m.content));
      if (m.role === "assistant" && /\[\[pedido\]\]/i.test(m.content)) d.appendChild(leadBtn());
    });
    suggestions();
  }
  function suggestions() {
    sug.innerHTML = "";
    if (S.msgs.length) { sug.hidden = true; return; }
    sug.hidden = false;
    var list = PAGE === "index" ? SUG.index : (SVC[PAGE] ? SUG.svc : SUG.other);
    list.forEach(function (q, i) {
      var b = document.createElement("button"); b.type = "button"; b.textContent = t(q);
      b.style.animationDelay = (i * 70) + "ms";
      b.addEventListener("click", function () { ask(t(q)); });
      sug.appendChild(b);
    });
  }
  function leadBtn() {
    var b = document.createElement("button"); b.type = "button"; b.className = "dx-cta"; b.innerHTML = ICON.team + "<span>" + esc(t(TX.lead)) + "</span>";
    b.addEventListener("click", function () { b.disabled = true; leadForm(); });
    return b;
  }
  function typing() {
    var d = bubble("assistant", '<span class="dx-dots" aria-label="…"><i></i><i></i><i></i></span>', "dx-wait"); return d;
  }

  // ---------------------------------------------------------------- conversa
  function ask(q) {
    q = (q || "").trim(); if (!q || busy) return;
    busy = true; sendBtn.disabled = true; sug.hidden = true;
    S.msgs.push({ role: "user", content: q.slice(0, 900) }); save();
    bubble("user", "<p>" + esc(q) + "</p>");
    ta.value = ""; grow();
    count("assistant-message");
    var wait = typing();
    var out = null, acc = "", raf = 0;
    function paint() {
      raf = 0;
      if (!out) { wait.remove(); out = bubble("assistant", "", "dx-live-msg"); }
      out.innerHTML = md(acc) + '<i class="dx-caret" aria-hidden="true"></i>'; scrollEnd();
    }
    function finish(text) {
      busy = false; sendBtn.disabled = false;
      if (raf) cancelAnimationFrame(raf);
      if (!out) { wait.remove(); out = bubble("assistant", ""); }
      out.classList.remove("dx-live-msg");
      out.innerHTML = md(text);
      S.msgs.push({ role: "assistant", content: text }); save();
      if (/\[\[pedido\]\]/i.test(text)) out.appendChild(leadBtn());
      scrollEnd();
      if (panel.hidden === false && window.innerWidth > 820) ta.focus({ preventScroll: true });
    }
    function fail(reason) {
      busy = false; sendBtn.disabled = false;
      if (out) out.remove(); else wait.remove();
      S.msgs.pop(); save();
      var d = bubble("assistant", md(reason === "session-limit" ? t(TX.limit) : t(TX.busy)));
      leadForm(true);
      return d;
    }
    var payload = { lang: lang, page: location.pathname, title: document.title, messages: S.msgs.slice(-16), stream: true };
    withSession(log, function (tok) {
      payload.token = tok;
      return fetch(CFG.api + "/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) }).then(function (r) {
        var ct = r.headers.get("Content-Type") || "";
        if (ct.indexOf("event-stream") < 0) return r.json().then(function (j) { j.__status = r.status; return j; });
        var reader = r.body.getReader(), dec = new TextDecoder(), buf = "", err = false;
        return (function pump() {
          return reader.read().then(function (x) {
            if (x.done) return { streamed: true, text: acc, err: err };
            buf += dec.decode(x.value, { stream: true });
            var i;
            while ((i = buf.indexOf("\n\n")) >= 0) {
              var ev = buf.slice(0, i); buf = buf.slice(i + 2);
              var line = ev.replace(/^data:\s?/, "");
              if (line === "[DONE]") continue;
              try { var j = JSON.parse(line); if (j.err) err = true; if (j.t) { acc += j.t; if (!raf) raf = requestAnimationFrame(paint); } } catch (e) {}
            }
            return pump();
          });
        })();
      });
    }).then(function (j) {
      if (j && j.streamed) { if (j.text.trim()) finish(j.text); else fail(); return; }
      if (j && j.reply) { finish(j.reply); return; }
      fail(j && j.reason);
    }).catch(function () { if (acc.trim()) finish(acc); else fail(); });
  }

  // ---------------------------------------------------------------- pedido dentro da conversa
  function transcript() {
    return S.msgs.slice(-14).map(function (m) { return (m.role === "user" ? "Visitante: " : "Assistente DASON: ") + m.content.replace(/\[\[pedido\]\]/gi, "").trim(); }).join("\n").slice(0, 4500);
  }
  function leadForm(fallback) {
    if (log.querySelector(".dx-form")) { log.querySelector(".dx-form input").focus(); return; }
    var f = document.createElement("form"); f.className = "dx-form"; f.noValidate = true;
    f.innerHTML = (fallback ? "" : '<p class="dx-fi">' + esc(t(TX.f_intro)) + "</p>") +
      '<label><span>' + esc(t(TX.f_name)) + '</span><input name="name" type="text" autocomplete="name" required></label>' +
      '<label><span>' + esc(t(TX.f_email)) + '</span><input name="email" type="email" autocomplete="email" required></label>' +
      '<label><span>' + esc(t(TX.f_co)) + '</span><input name="company" type="text" autocomplete="organization"></label>' +
      '<input name="website" class="dx-hp" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<label class="ck"><input name="ok" type="checkbox"><span>' + t(TX.f_ck) + "</span></label>" +
      '<p class="er" role="alert" hidden></p><div class="dx-fts"></div><button type="submit">' + esc(t(TX.f_send)) + "</button>";
    log.appendChild(f); scrollEnd();
    setTimeout(function () { f.querySelector("input").focus({ preventScroll: true }); }, 50);
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var g = function (n) { return (f.elements[n].value || "").trim(); };
      var er = f.querySelector(".er");
      if (!g("name") || !/^\S+@\S+\.\S+$/.test(g("email")) || !f.elements.ok.checked) { er.textContent = t(TX.f_err); er.hidden = false; return; }
      if (g("website")) return;
      er.hidden = true;
      var b = f.querySelector("button"); b.disabled = true; b.classList.add("dx-load");
      var d = { name: g("name"), email: g("email"), company: g("company"), need: NEED[PAGE] || "Ainda não sei", lang: lang, reply_language: lang, source: "assistant",
        page: location.pathname, website: "", consent: "Privacy Policy read and accepted, " + new Date().toISOString(),
        message: "Conversa com o Assistente DASON (" + location.pathname + "):\n" + (transcript() || "-"),
        _subject: "DASON | Pedido pelo assistente: " + g("name") };
      submitLead(d, f.querySelector(".dx-fts")).then(function (res) {
        count("assistant-request-sent"); S.leads++; save();
        f.remove(); done(res && res.id ? res : null);
      }).catch(function () { b.disabled = false; b.classList.remove("dx-load"); er.textContent = t(TX.f_fail); er.hidden = false; });
    });
  }
  function done(res) {
    var hh = new Date(res && res.received_at ? res.received_at : Date.now()).toLocaleTimeString([["en-GB", "pt-BR", "es-ES"][I]], { hour: "2-digit", minute: "2-digit" });
    var steps = [];
    if (res) {
      steps.push([t(TX.s_crm), res.id + " · " + hh]);
      steps.push([t(TX.s_pri), t(TX.pri[res.priority] || TX.pri.normal)]);
      if (res.ai_brief) steps.push([t(TX.s_brief), ""]);
      steps.push([t(TX.s_team), ""]);
      if (res.mail_client) steps.push([t(TX.s_mail), ""]);
    } else { steps.push([t(TX.s_team), hh]); }
    steps.push([t(TX.s_next), ""]);
    var html = "<p>" + esc(t(TX.done)) + '</p><ol class="dx-steps">' + steps.map(function (s, i) {
      return '<li style="animation-delay:' + (i * 0.5) + 's">' + CHECK + "<div>" + esc(s[0]) + (s[1] ? "<span>" + esc(s[1]) + "</span>" : "") + "</div></li>";
    }).join("") + '</ol><p class="dx-ex">' + esc(t(TX.behind)) + "</p>";
    bubble("assistant", html, "dx-done");
  }

  // ---------------------------------------------------------------- abrir, fechar, sugestão proativa
  var lastFocus = null;
  function open(opts) {
    opts = opts || {};
    if (panel.hidden) {
      lastFocus = document.activeElement;
      render();
      panel.hidden = false; root.classList.add("dx-on"); document.documentElement.classList.add("dx-lock"); fab.setAttribute("aria-expanded", "true");
      S.open = true; save(); count("assistant-open");
      hideNudge();
      if (CFG.api && CFG.sitekey && !(S.tok && S.tokExp > Date.now())) session(log).catch(function () {});
    }
    if (opts.ask) ask(opts.ask);
    else if (opts.prefill) { ta.value = opts.prefill; grow(); }
    setTimeout(function () { if (!panel.hidden) (window.innerWidth > 820 ? ta : root.querySelector('.dx-x')).focus({ preventScroll: true }); }, 60);
  }
  function close(back) {
    if (panel.hidden) return;
    panel.hidden = true; root.classList.remove("dx-on"); fab.setAttribute("aria-expanded", "false");
    document.documentElement.classList.remove("dx-lock");
    S.open = false; save();
    if (isIA()) history.replaceState(history.state, "", location.pathname + location.search);
    if (back === false) return;
    var f = lastFocus && lastFocus.isConnected && lastFocus !== document.body ? lastFocus : fab; f.focus({ preventScroll: true });
  }
  // endereço direto: dasontech.dev/#ia (também /en/#ia e /es/#ia) abre a conversa; ao fechar, o #ia sai do endereço
  function isIA() { return location.hash.toLowerCase() === "#ia"; }
  function grow() { ta.style.height = "auto"; ta.style.height = Math.min(ta.scrollHeight, 140) + "px"; }
  fab.addEventListener("click", function () { panel.hidden ? open() : close(); });
  root.querySelector(".dx-x").addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); close(); });
  document.addEventListener("pointerdown", function (e) { if (!panel.hidden && window.innerWidth > 820 && !root.contains(e.target) && !e.target.closest(".ckb")) close(false); });
  root.querySelector(".dx-reset").addEventListener("click", function () { S.msgs = []; save(); render(); ta.focus(); });
  root.querySelector(".dx-team").addEventListener("click", function () { leadForm(); });
  form.addEventListener("submit", function (e) { e.preventDefault(); ask(ta.value); });
  ta.addEventListener("input", grow);
  ta.addEventListener("keydown", function (e) { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); ask(ta.value); } });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !panel.hidden) { close(); }
    if (e.key === "Tab" && !panel.hidden && panel.contains(document.activeElement) && window.innerWidth < 560) {
      var f = panel.querySelectorAll("button:not([disabled]),textarea,input,a[href]"); if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    }
  });
  function hideNudge() { nudge.hidden = true; root.classList.remove("dx-nudging"); }
  nudge.querySelector(".dx-nx").addEventListener("click", function () { hideNudge(); S.nudged = true; save(); });
  nudge.querySelector(".dx-nt").addEventListener("click", function () { hideNudge(); open(); });
  if (false) {
    setTimeout(function () {
      if (!panel.hidden || S.nudged || document.hidden || (window.DASONFX && window.DASONFX.overlay())) return;
      nudge.querySelector(".dx-nt").textContent = SVC[PAGE] ? t(TX.nudge_svc).replace("%s", svcName()) : t(TX.nudge_home);
      nudge.hidden = false; root.classList.add("dx-nudging"); S.nudged = true; save();
      setTimeout(hideNudge, 14000);
    }, SVC[PAGE] ? 18000 : 26000);
  }
  S.open = false; save();

  window.DASON = {
    lang: lang, I: I, t: t, esc: esc, md: md, cfg: CFG, page: PAGE, svc: SVC, count: count,
    open: open, close: close, ask: function (q) { open({ ask: q }); },
    isOpen: function () { return !panel.hidden; },
    session: session, api: api, demo: demo, submitLead: submitLead,
    enabled: !!(CFG.api && CFG.sitekey), reduced: REDUCED
  };
  window.DasonAssistant = { open: open, close: close, enabled: window.DASON.enabled, submitLead: submitLead };
  function fromLink() { if (isIA()) open(); }
  window.addEventListener("hashchange", fromLink);
  if (document.readyState === "complete") fromLink(); else document.addEventListener("DOMContentLoaded", fromLink);
})();
