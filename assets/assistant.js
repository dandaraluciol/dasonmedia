/* Assistente DASON: modo guiado (sem IA). Textos em EN, PT, ES. */
(function () {
  "use strict";
  if (window.__dxLoaded) return; window.__dxLoaded = true;
  var lang = (document.documentElement.lang || "pt").slice(0, 2);
  var I = lang === "en" ? 0 : (lang === "es" ? 2 : 1);
  var LANGNAME = ["English", "Português", "Español"];
  var EP = "https://formspree.io/f/xeagleya";
  var CFG = window.DASON_CFG || {};
  var AIMODE = !!(CFG.api && CFG.sitekey);
  var KEY = "dason-assistant";
  function t(a) { return a[I]; }

  var SV = {
    "website-design": { n: ["Websites", "Sites", "Webs"], b: ["Websites that explain what you do and lead to contact.", "Sites que explicam o que você faz e levam ao contato.", "Webs que explican lo que haces y llevan al contacto."], need: "Website" },
    "landing-pages-online-stores": { n: ["Landing pages and online stores", "Landing pages e lojas virtuais", "Páginas de captación y tiendas online"], b: ["One page, one goal: sell or capture leads.", "Uma página, um objetivo: vender ou captar.", "Una página, un objetivo: vender o captar."], need: "Website" },
    "seo-geo-local-visibility": { n: ["SEO, GEO and content", "SEO, GEO e conteúdo", "SEO, GEO y contenido"], b: ["Be found on Google, on maps and in AI answers.", "Ser encontrado no Google, nos mapas e nas respostas de IA.", "Aparecer en Google, en los mapas y en las respuestas de IA."], need: "Content" },
    "brand-content-design": { n: ["Brand and content design", "Design de marca e conteúdo", "Diseño de marca y contenido"], b: ["One consistent identity across every channel.", "Uma identidade consistente em todos os canais.", "Una identidad coherente en todos los canales."], need: "Design" },
    "video-editing-production": { n: ["Video editing", "Edição de vídeos", "Edición de vídeo"], b: ["Your recordings, ready for social media, ads and presentations.", "As suas gravações, prontas para redes, anúncios e apresentações.", "Tus grabaciones, listas para redes, anuncios y presentaciones."], need: "Video" },
    "ai-customer-service": { n: ["AI customer service", "Atendimento com IA", "Atención con IA"], b: ["Instant replies on WhatsApp, Instagram and your website, at any hour.", "Resposta na hora no WhatsApp, no Instagram e no site, a qualquer hora.", "Respuesta al momento en WhatsApp, Instagram y la web, a cualquier hora."], need: "AI agent" },
    "crm-sales-management": { n: ["CRM and AI sales copilot", "CRM e copiloto comercial com IA", "CRM y copiloto comercial con IA"], b: ["Every lead recorded and your team knowing who to call first.", "Cada lead registrado e a equipe sabendo quem chamar primeiro.", "Cada lead registrado y el equipo sabiendo a quién llamar primero."], need: "CRM" },
    "ai-agents-automation": { n: ["Automation and AI agents", "Automação e agentes de IA", "Automatización y agentes de IA"], b: ["Repetitive work running on its own, with clear rules.", "O trabalho repetitivo rodando sozinho, com regras claras.", "El trabajo repetitivo funcionando solo, con reglas claras."], need: "AI agent" },
    "custom-software": { n: ["Custom systems and dashboards", "Sistemas sob medida e painéis", "Sistemas a medida y paneles"], b: ["Internal tools and your business numbers in one place.", "Ferramentas internas e os números do negócio num só lugar.", "Herramientas internas y los números del negocio en un solo lugar."], need: "System" }
  };
  var ORDER = ["website-design", "landing-pages-online-stores", "seo-geo-local-visibility", "brand-content-design", "video-editing-production", "ai-customer-service", "crm-sales-management", "ai-agents-automation", "custom-software"];

  var PAINS = [
    { l: ["Messages go unanswered", "Mensagens ficam sem resposta", "Mensajes que quedan sin respuesta"], s: ["ai-customer-service"],
      ex: ["Illustrative example: an AI agent answers price and delivery questions on WhatsApp at any hour, qualifies the customer and hands your team only those ready to buy.", "Exemplo ilustrativo: um atendente de IA responde no WhatsApp perguntas de preço e prazo a qualquer hora, qualifica o cliente e passa para a equipe só quem está pronto para comprar.", "Ejemplo ilustrativo: un agente de IA responde por WhatsApp preguntas de precio y plazo a cualquier hora, califica al cliente y pasa al equipo solo a quien está listo para comprar."] },
    { l: ["My team repeats the same tasks", "A equipe repete as mesmas tarefas", "El equipo repite las mismas tareas"], s: ["ai-agents-automation"],
      ex: ["Illustrative example: form data goes straight into the CRM, the weekly report builds itself and late customers get an automatic reminder.", "Exemplo ilustrativo: os dados do formulário entram sozinhos no CRM, o relatório semanal se monta sozinho e o cliente atrasado recebe um lembrete automático.", "Ejemplo ilustrativo: los datos del formulario entran solos en el CRM, el informe semanal se monta solo y el cliente atrasado recibe un recordatorio automático."] },
    { l: ["My tools don't talk to each other", "Minhas ferramentas não conversam", "Mis herramientas no se hablan"], s: ["crm-sales-management", "custom-software"],
      ex: ["Illustrative example: website, WhatsApp and spreadsheets feed one CRM, and a dashboard shows the whole funnel.", "Exemplo ilustrativo: site, WhatsApp e planilhas alimentam um CRM único, e um painel mostra o funil inteiro.", "Ejemplo ilustrativo: web, WhatsApp y hojas de cálculo alimentan un CRM único, y un panel muestra el embudo completo."] },
    { l: ["My website or social media don't bring customers", "Meu site ou minhas redes não trazem clientes", "Mi web o mis redes no traen clientes"], s: ["website-design", "seo-geo-local-visibility"],
      ex: ["Illustrative example: a website that explains what you do in seconds, shows up on Google and leads visitors to contact you.", "Exemplo ilustrativo: um site que explica o que você faz em segundos, aparece no Google e leva o visitante ao contato.", "Ejemplo ilustrativo: una web que explica lo que haces en segundos, aparece en Google y lleva al visitante al contacto."] }
  ];

  var FAQ = [
    { q: ["How does it start?", "Como começa?", "¿Cómo empieza?"], a: ["With a free diagnostic or a request. We reply with questions or a written proposal (scope, timeline and price). Work starts after you approve it, sign the contract and payment is confirmed.", "Com o diagnóstico gratuito ou um pedido. Respondemos com perguntas ou com uma proposta por escrito (escopo, prazo e valor). O trabalho começa depois que você aprova, assina o contrato e o pagamento é confirmado.", "Con el diagnóstico gratuito o una solicitud. Respondemos con preguntas o con una propuesta por escrito (alcance, plazo y precio). El trabajo empieza cuando la apruebas, firmas el contrato y se confirma el pago."], h: "contracting.html", hl: ["General Terms", "Condições Gerais", "Condiciones Generales"] },
    { q: ["Do you publish prices?", "Vocês publicam valores?", "¿Publicáis precios?"], a: ["No. Every project is different, so each proposal states the price, the currency and exactly what it covers.", "Não. Cada projeto é diferente, então cada proposta informa o valor, a moeda e exatamente o que ele cobre.", "No. Cada proyecto es diferente, así que cada propuesta indica el precio, la moneda y exactamente lo que cubre."] },
    { q: ["How do I pay?", "Como eu pago?", "¿Cómo pago?"], a: ["In full before work starts. Brazil: reais by Pix or card (up to 18x through the card issuer). Spain: euros by Bizum or bank transfer. Other countries: PayPal.", "Integralmente antes do início. Brasil: reais por Pix ou cartão (até 18x pela operadora). Espanha: euros por Bizum ou transferência. Outros países: PayPal.", "Íntegramente antes de empezar. Brasil: reales con Pix o tarjeta (hasta 18 cuotas con la emisora). España: euros con Bizum o transferencia. Otros países: PayPal."], h: "payments.html", hl: ["Payments and currencies", "Pagamentos e moedas", "Pagos y monedas"] },
    { q: ["What's included after delivery?", "O que está incluído depois da entrega?", "¿Qué incluye después de la entrega?"], a: ["Up to 2 rounds of adjustments per delivery and 30 days of support after the final delivery to fix faults. A monthly partnership is available if you want ongoing work.", "Até 2 rodadas de ajustes por entrega e 30 dias de suporte após a entrega final para corrigir falhas. Se quiser continuidade, existe o acompanhamento mensal.", "Hasta 2 rondas de ajustes por entrega y 30 días de soporte tras la entrega final para corregir fallos. Si quieres continuidad, existe el acompañamiento mensual."] },
    { q: ["Do you work with other countries?", "Atendem outros países?", "¿Trabajáis con otros países?"], a: ["Yes. DASON is a Brazilian company that works fully online, in the language you prefer. We reply in writing within 24 business hours.", "Sim. A DASON é uma empresa brasileira, 100% online, que atende no idioma de sua preferência. Respondemos por escrito em até 24 horas úteis.", "Sí. DASON es una empresa brasileña, 100% online, que atiende en el idioma que prefieras. Respondemos por escrito en un plazo de 24 horas hábiles."] }
  ];

  var TX = {
    title: ["DASON Assistant", "Assistente DASON", "Asistente DASON"],
    mode: ["Guided mode · automated", "Modo guiado · automático", "Modo guiado · automático"],
    fab: ["DASON Assistant", "Assistente DASON", "Asistente DASON"],
    close: ["Close assistant", "Fechar assistente", "Cerrar asistente"],
    hello: ["Hi! I'm the DASON Assistant, an automated assistant (not a person). I can show you what we do, help you find the right solution and send your request to the team. Where would you like to start?", "Olá! Sou o Assistente DASON, um assistente automático (não sou uma pessoa). Posso mostrar o que fazemos, ajudar a encontrar a solução certa e enviar o seu pedido para a equipe. Por onde quer começar?", "¡Hola! Soy el Asistente DASON, un asistente automático (no soy una persona). Puedo mostrarte lo que hacemos, ayudarte a encontrar la solución adecuada y enviar tu solicitud al equipo. ¿Por dónde quieres empezar?"],
    m_pain: ["I have a problem in my business", "Tenho um problema no meu negócio", "Tengo un problema en mi negocio"],
    m_serv: ["See the services", "Ver os serviços", "Ver los servicios"],
    m_prop: ["I want a proposal", "Quero uma proposta", "Quiero una propuesta"],
    m_faq: ["Questions: price, payment, deadlines", "Dúvidas: valores, pagamento, prazos", "Dudas: precios, pago, plazos"],
    m_hum: ["Talk to a person", "Falar com uma pessoa", "Hablar con una persona"],
    painq: ["What's slowing your business down the most?", "O que mais atrasa o seu negócio hoje?", "¿Qué frena más a tu negocio hoy?"],
    other: ["Something else", "Outra coisa", "Otra cosa"],
    rec: ["This is the solution that fits:", "Esta é a solução que combina:", "Esta es la solución que encaja:"],
    see: ["See the page", "Ver a página", "Ver la página"],
    want: ["I want this", "Quero isso", "Lo quiero"],
    back: ["Back to the start", "Voltar ao início", "Volver al inicio"],
    sizeq: ["To point you better: how big is the business?", "Para orientar melhor: qual o tamanho do negócio?", "Para orientarte mejor: ¿qué tamaño tiene el negocio?"],
    sizes: [["Just me", ["Just me", "Somente eu", "Solo yo"]], ["2-10", ["2 to 10 people", "2 a 10 pessoas", "2 a 10 personas"]], ["11-50", ["11 to 50 people", "11 a 50 pessoas", "11 a 50 personas"]], ["51-200", ["51 to 200 people", "51 a 200 pessoas", "51 a 200 personas"]], ["200+", ["More than 200", "Mais de 200", "Más de 200"]]],
    whenq: ["And when would you like to start?", "E quando gostaria de começar?", "¿Y cuándo te gustaría empezar?"],
    whens: [["Right away", ["Right away", "O quanto antes", "Cuanto antes"]], ["1-3 months", ["In 1 to 3 months", "Em 1 a 3 meses", "En 1 a 3 meses"]], ["Exploring", ["Just exploring", "Só explorando", "Solo explorando"]]],
    offer: ["Thanks. Shall I send this to the team? They will reply in writing within 24 business hours, with questions or a proposal. Sending a request starts no service and costs nothing.", "Obrigado. Posso enviar isso para a equipe? Ela responde por escrito em até 24 horas úteis, com perguntas ou uma proposta. Enviar o pedido não inicia nenhum serviço e não tem custo.", "Gracias. ¿Envío esto al equipo? Responde por escrito en un plazo de 24 horas hábiles, con preguntas o una propuesta. Enviar la solicitud no inicia ningún servicio y no tiene coste."],
    yes: ["Yes, send it", "Sim, enviar", "Sí, enviar"],
    later: ["Not now", "Agora não", "Ahora no"],
    servq: ["Our 9 solutions. Which one interests you?", "As nossas 9 soluções. Qual interessa a você?", "Nuestras 9 soluciones. ¿Cuál te interesa?"],
    faqq: ["Choose a question:", "Escolha uma dúvida:", "Elige una duda:"],
    more: ["Another question", "Outra dúvida", "Otra duda"],
    hum: ["You can write to contato@dasontech.dev or to @dasontech on Instagram. A person on the team replies in writing within 24 business hours. You can also leave your request here and we'll get back to you.", "Você pode escrever para contato@dasontech.dev ou para @dasontech no Instagram. Uma pessoa da equipe responde por escrito em até 24 horas úteis. Se preferir, deixe o seu pedido aqui e entramos em contato.", "Puedes escribir a contato@dasontech.dev o a @dasontech en Instagram. Una persona del equipo responde por escrito en un plazo de 24 horas hábiles. Si prefieres, deja tu solicitud aquí y te contactamos."],
    leave: ["Leave my request", "Deixar meu pedido", "Dejar mi solicitud"],
    propq: ["Great. Tell me in a few words what you need, and I'll send it to the team.", "Ótimo. Conte em poucas palavras do que você precisa, e eu envio para a equipe.", "Genial. Cuéntame en pocas palabras qué necesitas y lo envío al equipo."],
    f_name: ["Name", "Nome", "Nombre"], f_email: ["Email", "E-mail", "Email"], f_msg: ["Anything else? (optional)", "Algo mais? (opcional)", "¿Algo más? (opcional)"],
    f_need: ["What do you need?", "Do que você precisa?", "¿Qué necesitas?"],
    f_ck: ["I have read the <a href=\"privacy.html\">Privacy Policy</a> and agree that DASON uses these details to answer my request.", "Li a <a href=\"privacy.html\">Política de Privacidade</a> e concordo que a DASON use estes dados para responder ao meu pedido.", "He leído la <a href=\"privacy.html\">Política de privacidad</a> y acepto que DASON use estos datos para responder a mi solicitud."],
    f_send: ["Send request", "Enviar pedido", "Enviar solicitud"],
    f_err: ["Please fill in name, a valid email and tick the box.", "Preencha nome, um e-mail válido e marque a caixa.", "Rellena nombre, un email válido y marca la casilla."],
    f_fail: ["It couldn't be sent right now. Try again, or write to contato@dasontech.dev.", "Não foi possível enviar agora. Tente de novo, ou escreva para contato@dasontech.dev.", "No se pudo enviar ahora. Inténtalo de nuevo o escribe a contato@dasontech.dev."],
    f_fine: ["Controller: DASON LTDA. Purpose: answer your request. Recipients: Formspree (USA) and our email provider. Rights and details in the Privacy Policy.", "Responsável: DASON LTDA. Finalidade: responder ao seu pedido. Destinatários: Formspree (EUA) e o nosso provedor de e-mail. Direitos e detalhes na Política de Privacidade.", "Responsable: DASON LTDA. Finalidad: responder a tu solicitud. Destinatarios: Formspree (EE. UU.) y nuestro proveedor de email. Derechos y detalles en la Política de privacidad."],
    done: ["Done. Here's what just happened with your request:", "Pronto. Veja o que acabou de acontecer com o seu pedido:", "Listo. Mira lo que acaba de pasar con tu solicitud:"],
    s1: ["Request received", "Pedido recebido", "Solicitud recibida"],
    s2: ["Summary of this conversation sent to the DASON team", "Resumo desta conversa enviado para a equipe da DASON", "Resumen de esta conversación enviado al equipo de DASON"],
    s3: ["Language for the reply", "Idioma de atendimento", "Idioma de atención"],
    s4: ["Next step: written reply within 24 business hours", "Próximo passo: resposta por escrito em até 24 horas úteis", "Siguiente paso: respuesta por escrito en 24 horas hábiles"],
    behind: ["This flow is itself an example of what DASON builds: service, lead capture and automation working together.", "Este fluxo é um exemplo do que a DASON constrói: atendimento, captação e automação trabalhando juntos.", "Este flujo es un ejemplo de lo que DASON construye: atención, captación y automatización trabajando juntas."],
    restart: ["Start over", "Recomeçar", "Empezar de nuevo"],
    foot: ["Automated assistant, no AI in this mode. Nothing is saved until you send a request.", "Assistente automático, sem IA neste modo. Nada é guardado até você enviar um pedido.", "Asistente automático, sin IA en este modo. No se guarda nada hasta que envíes una solicitud."],
    mode_ai: ["AI assistant · free or guided chat", "Assistente de IA · conversa livre ou guiada", "Asistente de IA · conversación libre o guiada"],
    hello_ai: ["Hi! I'm the DASON Assistant, an AI assistant (not a person). Write your question below or choose an option. I can explain what we do, suggest the right solution and send your request to the team.", "Olá! Sou o Assistente DASON, um assistente de inteligência artificial (não sou uma pessoa). Escreva sua pergunta abaixo ou escolha uma opção. Posso explicar o que fazemos, indicar a solução certa e enviar o seu pedido para a equipe.", "¡Hola! Soy el Asistente DASON, un asistente de inteligencia artificial (no soy una persona). Escribe tu pregunta abajo o elige una opción. Puedo explicarte lo que hacemos, indicarte la solución adecuada y enviar tu solicitud al equipo."],
    foot_ai: ["AI assistant: answers may contain mistakes; the team confirms everything in writing. Nothing is saved unless you send a request.", "Assistente de IA: as respostas podem conter erros; a equipe confirma tudo por escrito. Nada é guardado se você não enviar um pedido.", "Asistente de IA: las respuestas pueden contener errores; el equipo lo confirma todo por escrito. No se guarda nada si no envías una solicitud."],
    ph: ["Write your question…", "Escreva sua pergunta…", "Escribe tu pregunta…"],
    send: ["Send", "Enviar", "Enviar"],
    typing: ["Writing…", "Escrevendo…", "Escribiendo…"],
    verify: ["Quick security check so the assistant can't be abused:", "Uma verificação rápida de segurança, para evitar abusos:", "Una verificación rápida de seguridad, para evitar abusos:"],
    fallback: ["Free chat isn't available right now, but I can keep helping with the options below.", "A conversa livre não está disponível agora, mas sigo ajudando com as opções abaixo.", "La conversación libre no está disponible ahora, pero sigo ayudando con las opciones de abajo."],
    lead_btn: ["Send my request to the team", "Enviar meu pedido à equipe", "Enviar mi solicitud al equipo"],
    menu_btn: ["Options", "Opções", "Opciones"],
    a1: ["Request registered in DASON's CRM", "Pedido registrado no CRM da DASON", "Solicitud registrada en el CRM de DASON"],
    a2: ["Priority calculated", "Prioridade calculada", "Prioridad calculada"],
    a3: ["Team notified by email with a summary", "Equipe avisada por e-mail com o resumo", "Equipo avisado por email con el resumen"],
    a4: ["Confirmation sent to your email", "Confirmação enviada para o seu e-mail", "Confirmación enviada a tu email"],
    pri: { "alta": ["high", "alta", "alta"], "média": ["medium", "média", "media"], "normal": ["normal", "normal", "normal"] }
  };

  var LOGO = '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M0,0 H48 A50,50 0 0 1 48,100 H0 Z M24,24 V76 H46 A26,26 0 0 0 46,24 Z" fill="currentColor" fill-rule="evenodd"></path><rect x="34" y="38" width="16" height="24" fill="#6E6E75"></rect></svg>';
  var CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7.5" fill="none" stroke="#2f9e5b"></circle><path d="M4.5 8.2l2.3 2.3 4.7-5" fill="none" stroke="#2f9e5b" stroke-width="1.6"></path></svg>';

  // state
  var S = { open: false, log: [], step: "menu", ctx: {} };
  try { var raw = sessionStorage.getItem(KEY); if (raw) { var o = JSON.parse(raw); if (o && o.log) S = o; } } catch (e) {}
  function save() { try { sessionStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  function count(p) { try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: p, title: p, event: true }); } catch (e) {} }

  // DOM
  var fab = document.createElement("button");
  fab.type = "button"; fab.className = "dx-fab"; fab.setAttribute("aria-haspopup", "dialog"); fab.setAttribute("aria-expanded", "false");
  fab.innerHTML = LOGO.replace('fill="currentColor"', 'fill="#09090A"') + '<span></span><i class="dot" aria-hidden="true"></i>';
  fab.querySelector("span").textContent = t(TX.fab);
  var panel = document.createElement("div");
  panel.className = "dx-panel"; panel.hidden = true; panel.setAttribute("role", "dialog"); panel.setAttribute("aria-modal", "false"); panel.setAttribute("aria-label", t(TX.title));
  panel.innerHTML = '<div class="dx-head">' + LOGO.replace('fill="currentColor"', 'fill="#EDEDEE"') + '<div><b></b><small></small></div><span class="sp"></span><button type="button" class="dx-x"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13" stroke="currentColor" stroke-width="1.6"></path></svg></button></div>' +
    '<div class="dx-log" aria-live="polite"></div><div class="dx-act"></div><div class="dx-ts"></div><form class="dx-in" hidden><textarea rows="1" maxlength="800"></textarea><button type="submit"></button></form><div class="dx-foot"></div>';
  panel.querySelector("b").textContent = t(TX.title);
  panel.querySelector("small").textContent = t(AIMODE ? TX.mode_ai : TX.mode);
  panel.querySelector(".dx-x").setAttribute("aria-label", t(TX.close));
  panel.querySelector(".dx-foot").textContent = t(AIMODE ? TX.foot_ai : TX.foot);
  var logEl = panel.querySelector(".dx-log"), act = panel.querySelector(".dx-act"), inForm = panel.querySelector(".dx-in"), inBox = inForm.querySelector("textarea"), tsBox = panel.querySelector(".dx-ts");
  inBox.placeholder = t(TX.ph); inBox.setAttribute("aria-label", t(TX.ph)); inForm.querySelector("button").textContent = t(TX.send);
  function aiOn() { return AIMODE && !S.aiOff; }
  function syncInput() { inForm.hidden = !aiOn() || S.step === "form" || S.step === "done"; }

  function esc(s) { var d = document.createElement("div"); d.textContent = s; return d.innerHTML; }
  function addMsg(who, html, keep) {
    var m = { w: who, h: html };
    if (keep !== false) S.log.push(m);
    renderMsg(m); save();
  }
  function renderMsg(m) {
    var d = document.createElement("div"); d.className = "dx-m " + (m.w === "u" ? "u" : "b"); d.innerHTML = m.h; logEl.appendChild(d);
    logEl.scrollTop = logEl.scrollHeight;
  }
  function opts(list) {
    act.innerHTML = ""; var w = document.createElement("div"); w.className = "dx-opts";
    list.forEach(function (o) {
      var el;
      if (o.href) { el = document.createElement("a"); el.href = o.href; }
      else { el = document.createElement("button"); el.type = "button"; el.addEventListener("click", function () { if (o.say !== false) addMsg("u", esc(o.label)); o.go(); }); }
      el.textContent = o.label; if (o.pri) el.className = "pri"; w.appendChild(el);
    });
    act.appendChild(w);
    logEl.scrollTop = logEl.scrollHeight;
    if (S.open && panel.contains(document.activeElement) === false && document.activeElement !== fab) { var f0 = w.querySelector("button,a"); if (f0) f0.focus({ preventScroll: true }); }
  }
  function setStep(s) { S.step = s; save(); syncInput(); }

  function menu() {
    setStep("menu");
    opts([
      { label: t(TX.m_pain), go: pain },
      { label: t(TX.m_serv), go: services },
      { label: t(TX.m_prop), go: proposal },
      { label: t(TX.m_faq), go: faq },
      { label: t(TX.m_hum), go: human }
    ]);
  }
  function pain() {
    setStep("pain"); addMsg("b", esc(t(TX.painq)));
    var l = PAINS.map(function (p, i) { return { label: t(p.l), go: function () { S.ctx.pain = p.l[1]; recommend(p); } }; });
    l.push({ label: t(TX.other), go: proposal });
    opts(l);
  }
  function recommend(p) {
    setStep("rec");
    var links = p.s.map(function (sl) { return '<a href="' + sl + '.html">' + esc(t(SV[sl].n)) + "</a>"; }).join(" + ");
    S.ctx.service = p.s.map(function (sl) { return SV[sl].n[1]; }).join(" + ");
    S.ctx.need = SV[p.s[0]].need;
    addMsg("b", esc(t(TX.rec)) + " " + links + "." + '<span class="ex">' + esc(t(p.ex)) + "</span>");
    opts([
      { label: t(TX.want), pri: true, go: size },
      { label: t(TX.see), href: p.s[0] + ".html", say: false },
      { label: t(TX.back), go: function () { menu(); } }
    ]);
  }
  function size() {
    setStep("size"); addMsg("b", esc(t(TX.sizeq)));
    opts(TX.sizes.map(function (z) { return { label: t(z[1]), go: function () { S.ctx.size = z[0]; when(); } }; }));
  }
  function when() {
    setStep("when"); addMsg("b", esc(t(TX.whenq)));
    opts(TX.whens.map(function (z) { return { label: t(z[1]), go: function () { S.ctx.start = z[0]; offer(); } }; }));
  }
  function offer() {
    setStep("offer"); addMsg("b", esc(t(TX.offer)));
    opts([{ label: t(TX.yes), pri: true, go: form }, { label: t(TX.later), go: function () { menu(); } }]);
  }
  function services() {
    setStep("serv"); addMsg("b", esc(t(TX.servq)));
    opts(ORDER.map(function (sl) { return { label: t(SV[sl].n), go: function () { svc(sl); } }; }).concat([{ label: t(TX.back), go: menu }]));
  }
  function svc(sl) {
    setStep("svc"); S.ctx.service = SV[sl].n[1]; S.ctx.need = SV[sl].need;
    addMsg("b", "<strong>" + esc(t(SV[sl].n)) + "</strong>. " + esc(t(SV[sl].b)));
    opts([{ label: t(TX.want), pri: true, go: size }, { label: t(TX.see), href: sl + ".html", say: false }, { label: t(TX.m_serv), go: services }]);
  }
  function proposal() {
    setStep("prop"); S.ctx.need = S.ctx.need || "Diagnosis"; addMsg("b", esc(t(TX.propq))); form(true);
  }
  function faq() {
    setStep("faq"); addMsg("b", esc(t(TX.faqq)));
    opts(FAQ.map(function (f) { return { label: t(f.q), go: function () {
      addMsg("b", esc(t(f.a)) + (f.h ? ' <a href="' + f.h + '">' + esc(t(f.hl)) + "</a>." : ""));
      opts([{ label: t(TX.more), go: faq }, { label: t(TX.m_prop), go: proposal }, { label: t(TX.back), go: menu }]);
    } }; }).concat([{ label: t(TX.back), go: menu }]));
  }
  function human() {
    setStep("hum"); addMsg("b", esc(t(TX.hum)).replace("contato@dasontech.dev", '<a href="mailto:contato@dasontech.dev">contato@dasontech.dev</a>').replace("@dasontech", '<a href="https://www.instagram.com/dasontech/" target="_blank" rel="noopener">@dasontech</a>'));
    opts([{ label: t(TX.leave), pri: true, go: function () { S.ctx.need = S.ctx.need || "Diagnosis"; form(); } }, { label: t(TX.back), go: menu }]);
  }

  // ---------- conversa livre (servidor próprio + IA gratuita)
  var tsLoaded = null;
  function loadTS() {
    if (tsLoaded) return tsLoaded;
    tsLoaded = new Promise(function (res, rej) { var sc = document.createElement("script"); sc.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit"; sc.async = true; sc.onload = res; sc.onerror = rej; document.head.appendChild(sc); });
    return tsLoaded;
  }
  function turnstile(box) {
    box = box || tsBox;
    return loadTS().then(function () { return new Promise(function (res, rej) {
      box.innerHTML = ""; var note = document.createElement("p"); note.className = "dx-tsn"; note.textContent = t(TX.verify); var w = document.createElement("div"); box.appendChild(note); box.appendChild(w);
      window.turnstile.render(w, { sitekey: CFG.sitekey, language: ["en", "pt-br", "es"][I], theme: "dark", appearance: "interaction-only",
        callback: function (tk) { box.innerHTML = ""; res(tk); }, "error-callback": function () { box.innerHTML = ""; rej(new Error("ts")); }, "timeout-callback": function () { box.innerHTML = ""; rej(new Error("ts")); } });
    }); });
  }
  function api(path, body) {
    return fetch(CFG.api + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { j.__status = r.status; return j; }); });
  }
  function ensureSession(box) {
    if (S.tok && S.tokExp > Date.now()) return Promise.resolve(S.tok);
    return turnstile(box).then(function (tk) { return api("/api/session", { turnstile: tk }); }).then(function (j) {
      if (!j.token) throw new Error("session"); S.tok = j.token; S.tokExp = Date.now() + 110 * 60 * 1000; save(); return S.tok;
    });
  }
  function linkify(text) {
    return esc(text).replace(/\b([a-z]+(?:-[a-z]+)*\.html)\b/g, function (m, f) { var sl = f.replace(".html", ""); var label = SV[sl] ? t(SV[sl].n) : f; return '<a href="' + f + '">' + esc(label) + "</a>"; });
  }
  function aiFallback() { S.aiOff = true; save(); addMsg("b", esc(t(TX.fallback))); menu(); }
  function ask(q) {
    q = q.trim().slice(0, 800); if (!q) return;
    S.chat = S.chat || []; S.chat.push({ role: "user", content: q }); addMsg("u", esc(q)); setStep("chat");
    act.innerHTML = ""; var ty = document.createElement("div"); ty.className = "dx-m b dx-ty"; ty.textContent = t(TX.typing); logEl.appendChild(ty); logEl.scrollTop = logEl.scrollHeight;
    inForm.querySelector("button").disabled = true;
    ensureSession().then(function (tok) { return api("/api/chat", { token: tok, lang: ["en", "pt", "es"][I], page: location.pathname, messages: S.chat.slice(-12) }); })
      .then(function (j) {
        ty.remove(); inForm.querySelector("button").disabled = false;
        if (j.__status === 401) { S.tok = null; save(); }
        if (!j.reply) return aiFallback();
        S.chat.push({ role: "assistant", content: j.reply }); addMsg("b", linkify(j.reply)); count("assistant-ai-reply");
        opts([{ label: t(TX.lead_btn), pri: true, go: function () { S.ctx.need = S.ctx.need || "Diagnosis"; form(); } }, { label: t(TX.menu_btn), go: menu }]);
      })
      .catch(function () { ty.remove(); inForm.querySelector("button").disabled = false; aiFallback(); });
  }
  inForm.addEventListener("submit", function (e) { e.preventDefault(); var v = inBox.value; inBox.value = ""; ask(v); });
  inBox.addEventListener("keydown", function (e) { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); inForm.requestSubmit ? inForm.requestSubmit() : inForm.dispatchEvent(new Event("submit")); } });

  function form(withNeed) {
    setStep("form"); act.innerHTML = "";
    var f = document.createElement("form"); f.className = "dx-form"; f.noValidate = true;
    f.innerHTML = (withNeed ? '<label>' + esc(t(TX.f_need)) + '<textarea name="need" rows="3"></textarea></label>' : "") +
      '<label>' + esc(t(TX.f_name)) + '<input type="text" name="name" autocomplete="name" required></label>' +
      '<label>' + esc(t(TX.f_email)) + '<input type="email" name="email" autocomplete="email" required></label>' +
      (withNeed ? "" : '<label>' + esc(t(TX.f_msg)) + '<textarea name="msg" rows="2"></textarea></label>') +
      '<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">' +
      '<label class="ck"><input type="checkbox" name="ok"><span>' + t(TX.f_ck) + '</span></label>' +
      '<p class="er" role="alert" hidden></p><button type="submit"></button><p class="fine"></p>';
    f.querySelector("button").textContent = t(TX.f_send) + " →";
    f.querySelector(".fine").textContent = t(TX.f_fine);
    f.addEventListener("submit", function (e) { e.preventDefault(); send(f); });
    act.appendChild(f);
    logEl.scrollTop = logEl.scrollHeight;
    var first = f.querySelector("textarea,input"); if (first && S.open) first.focus();
  }
  function send(f) {
    var g = function (n) { var el = f.elements[n]; return el ? el.value.trim() : ""; };
    var er = f.querySelector(".er");
    var ok = g("name") && /^\S+@\S+\.\S+$/.test(g("email")) && f.elements.ok.checked;
    if (!ok) { er.textContent = t(TX.f_err); er.hidden = false; return; }
    if (g("website")) return;
    er.hidden = true;
    var sb = f.querySelector("button"); sb.disabled = true;
    var c = S.ctx, summary = [
      "Origem: Assistente DASON (modo guiado)",
      c.pain ? "Problema: " + c.pain : "", c.service ? "Solução indicada: " + c.service : "",
      c.size ? "Tamanho: " + c.size : "", c.start ? "Quando começar: " + c.start : "",
      g("need") ? "Pedido: " + g("need") : "", g("msg") ? "Mensagem: " + g("msg") : "",
      "Página: " + location.pathname
    ].filter(Boolean).join("\n");
    var d = { _subject: "DASON | Pedido pelo assistente: " + g("name"), name: g("name"), email: g("email"), need: c.need || "Diagnosis", size: c.size || "", start: c.start || "",
      message: summary, reply_language: ["en", "pt", "es"][I], lang: lang, source: "assistant", website: "",
      consent: "Privacy Policy read and accepted, " + new Date().toISOString() };
    if (S.chat && S.chat.length) d.message += "\n\nConversa com o assistente de IA:\n" + S.chat.slice(-10).map(function (m) { return (m.role === "user" ? "Visitante: " : "Assistente: ") + m.content; }).join("\n").slice(0, 2500);
    if (AIMODE) {
      d.page = location.pathname;
      submitLead(d).then(function (j) { done(j.id ? j : null); })
        .catch(function () { sb.disabled = false; er.textContent = t(TX.f_fail); er.hidden = false; });
      return;
    }
    fetch(EP, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(d) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (j) { if (j && (j.ok === false || j.error)) throw 0; done(); })
      .catch(function () { sb.disabled = false; er.textContent = t(TX.f_fail); er.hidden = false; });
  }
  function done(res) {
    count("assistant-request-sent");
    var hh = new Date(res && res.received_at ? res.received_at : Date.now()).toLocaleTimeString([["en-GB", "pt-BR", "es-ES"][I]], { hour: "2-digit", minute: "2-digit" });
    var steps = [[t(TX.s1), hh], [t(TX.s2), ""], [t(TX.s3) + ": " + LANGNAME[I], ""], [t(TX.s4), ""]];
    if (res && res.id) {
      steps = [[t(TX.a1), res.id + " · " + hh], [t(TX.a2) + ": " + t(TX.pri[res.priority] || TX.pri.normal), ""]];
      if (res.mail_team) steps.push([t(TX.a3), ""]);
      if (res.mail_client) steps.push([t(TX.a4), ""]);
      steps.push([t(TX.s3) + ": " + LANGNAME[I], ""], [t(TX.s4), ""]);
    }
    var html = esc(t(TX.done)) + '<ul class="dx-steps">' + steps.map(function (s, i) {
      return '<li style="animation-delay:' + (i * 0.45) + 's">' + CHECK + "<div>" + esc(s[0]) + (s[1] ? "<span>" + esc(s[1]) + "</span>" : "") + "</div></li>";
    }).join("") + '</ul><span class="ex">' + esc(t(TX.behind)) + "</span>";
    addMsg("b", html); S.ctx = {}; S.chat = []; setStep("done");
    opts([{ label: t(TX.restart), go: function () { reset(); } }]);
  }
  function reset() { S.log = []; S.ctx = {}; S.chat = []; logEl.innerHTML = ""; save(); start(); }
  function start() { addMsg("b", esc(t(AIMODE ? TX.hello_ai : TX.hello))); menu(); }

  function restore() {
    logEl.innerHTML = ""; S.log.forEach(renderMsg);
    var st = S.step;
    if (!S.log.length) return start();
    if (st === "done") return opts([{ label: t(TX.restart), go: reset }]);
    if (st === "form" || st === "prop") return form(st === "prop");
    menu(); syncInput();
  }

  function open() {
    S.open = true; save(); panel.hidden = false; fab.hidden = true; fab.setAttribute("aria-expanded", "true");
    if (!logEl.childNodes.length) restore();
    syncInput();
    count("assistant-open");
    var b = act.querySelector("button,a,textarea,input"); if (b) b.focus();
  }
  function close() { S.open = false; save(); panel.hidden = true; fab.hidden = false; fab.setAttribute("aria-expanded", "false"); fab.focus(); }
  fab.addEventListener("click", open);
  panel.querySelector(".dx-x").addEventListener("click", close);
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && S.open) close(); });

  function mount() {
    document.body.appendChild(fab); document.body.appendChild(panel);
    if (S.open) { open(); }
    document.querySelectorAll('a[href="#assistant"]').forEach(function (a) { a.addEventListener("click", function (e) { e.preventDefault(); open(); }); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount); else mount();
  // usado pelo formulário da página inicial quando o servidor próprio está configurado
  // envio pelo servidor próprio; se ele falhar, ou se o e-mail para a equipe não sair, o pedido também vai pelo Formspree (nenhum pedido se perde)
  function fsPost(d) {
    var x = {}; for (var k in d) if (k !== "token") x[k] = d[k];
    if (!x._subject) x._subject = "DASON | Pedido: " + x.name;
    return fetch(EP, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(x) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (j) { if (j && (j.ok === false || j.error)) throw 0; return { ok: true }; });
  }
  function submitLead(d, box) {
    return ensureSession(box).then(function (tok) { d.token = tok; return api("/api/lead", d); })
      .then(function (j) {
        if (!j.ok) throw new Error("lead");
        if (!j.mail_team) { var c = {}; for (var k in d) c[k] = d[k]; c.message = (d.message || "") + "\n\nID no CRM: " + j.id; fsPost(c).catch(function () {}); }
        return j;
      })
      .catch(function () { return fsPost(d); });
  }
  window.DasonAssistant = { open: open, close: close, enabled: AIMODE, submitLead: submitLead };
})();
