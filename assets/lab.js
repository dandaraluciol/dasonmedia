/* Laboratório DASON: demonstrações práticas com IA real (Cloudflare Workers AI) e automação animada.
   Cada bloco <div class="lab" data-lab="home|triage|lead|plan|site|seo|content|video|kpi"> vira um laboratório.
   Mostra primeiro um exemplo pronto (identificado como exemplo); o visitante pode rodar o próprio caso com a IA. */
(function () {
  "use strict";
  var boxes = document.querySelectorAll(".lab[data-lab]");
  if (!boxes.length) return;
  var lang = (document.documentElement.lang || "pt").slice(0, 2), I = lang === "en" ? 0 : (lang === "es" ? 2 : 1);
  var RM = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function t(a) { return a[I]; }
  function e(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function arr(x) { return Array.isArray(x) ? x : (x ? [x] : []); }

  var UI = {
    input: ["Input", "Entrada", "Entrada"], output: ["Result", "Resultado", "Resultado"],
    run: ["Run with AI", "Executar com IA", "Ejecutar con IA"], running: ["Processing…", "Processando…", "Procesando…"],
    example: ["Example result", "Exemplo de resultado", "Ejemplo de resultado"], live: ["Generated now by AI", "Gerado agora por IA", "Generado ahora por IA"],
    try: ["Try:", "Teste:", "Prueba:"],
    note: ["Real AI demo (Cloudflare Workers AI). What you type here is not stored. Don't include personal data.", "Demonstração com IA real (Cloudflare Workers AI). O que você digita aqui não é guardado. Não inclua dados pessoais.", "Demostración con IA real (Cloudflare Workers AI). Lo que escribas aquí no se guarda. No incluyas datos personales."],
    short: ["Write a little more so the AI has context.", "Escreva um pouco mais para a IA ter contexto.", "Escribe un poco más para que la IA tenga contexto."],
    busy: ["The AI is under high demand right now. The example above shows what it does, and the assistant can explain it for your case.", "A IA está com alta demanda agora. O exemplo mostra o que ela faz, e o assistente pode explicar para o seu caso.", "La IA tiene mucha demanda ahora. El ejemplo muestra lo que hace y el asistente puede explicarlo para tu caso."],
    want: ["I want this in my business", "Quero isso no meu negócio", "Lo quiero en mi negocio"],
    prop: ["Request a proposal with this example", "Pedir proposta com este exemplo", "Pedir propuesta con este ejemplo"],
    pmsg: ["I tried the %s demo on your site with: \"%t\". I'd like something like this in my business.", "Testei a demonstração de %s no site com: \"%t\". Quero algo assim no meu negócio.", "Probé la demostración de %s en la web con: \"%t\". Quiero algo así en mi negocio."],
    ask: ["I just tried the %s demo on your site. How would this work in my business?", "Acabei de testar a demonstração de %s no site. Como isso funcionaria no meu negócio?", "Acabo de probar la demostración de %s en la web. ¿Cómo funcionaría en mi negocio?"],
    replay: ["Replay", "Rodar de novo", "Repetir"]
  };
  var K = {
    urgency: { high: ["High", "Alta", "Alta"], medium: ["Medium", "Média", "Media"], low: ["Low", "Baixa", "Baja"] },
    sentiment: { positive: ["Positive", "Positivo", "Positivo"], neutral: ["Neutral", "Neutro", "Neutro"], negative: ["Negative", "Negativo", "Negativo"] },
    temp: { hot: ["Hot", "Quente", "Caliente"], warm: ["Warm", "Morno", "Templado"], cold: ["Cold", "Frio", "Frío"] }
  };
  var L = {
    intent: ["Intent", "Intenção", "Intención"], urgency: ["Urgency", "Urgência", "Urgencia"], sentiment: ["Sentiment", "Sentimento", "Sentimiento"], language: ["Language", "Idioma", "Idioma"],
    reply: ["Reply ready to send", "Resposta pronta para enviar", "Respuesta lista para enviar"], action: ["Automatic next action", "Próxima ação automática", "Siguiente acción automática"],
    score: ["Lead score", "Pontuação do lead", "Puntuación del lead"], why: ["Why", "Por quê", "Por qué"], next: ["Next step", "Próximo passo", "Siguiente paso"], channel: ["Best channel", "Melhor canal", "Mejor canal"], follow: ["Follow-up message", "Mensagem de follow-up", "Mensaje de seguimiento"],
    trigger: ["Trigger", "Gatilho", "Disparador"], outcome: ["Result", "Resultado", "Resultado"], human: ["Where a person decides", "Onde uma pessoa decide", "Dónde decide una persona"],
    sections: ["Page sections", "Seções da página", "Secciones de la página"], google: ["How it shows on Google", "Como aparece no Google", "Cómo aparece en Google"],
    keywords: ["Searches to win", "Buscas para conquistar", "Búsquedas a conquistar"], faq: ["FAQ for Google and AI answers", "Perguntas para o Google e respostas de IA", "Preguntas para Google y respuestas de IA"], profile: ["Business Profile tip", "Dica para o Perfil da Empresa", "Consejo para el Perfil de Empresa"],
    tone: ["Voice", "Voz da marca", "Voz de marca"], pillars: ["Content pillars", "Pilares de conteúdo", "Pilares de contenido"], posts: ["Post ideas", "Ideias de posts", "Ideas de posts"],
    hook: ["Hook (first 3 seconds)", "Gancho (3 primeiros segundos)", "Gancho (primeros 3 segundos)"], structure: ["Edit structure", "Estrutura da edição", "Estructura de la edición"], captions: ["Captions", "Legendas", "Subtítulos"], formats: ["Delivery formats", "Formatos de entrega", "Formatos de entrega"], cta: ["Closing call to action", "Chamada final", "Llamada final"],
    kpis: ["Indicators on the dashboard", "Indicadores no painel", "Indicadores en el panel"], alerts: ["Automatic alerts", "Alertas automáticos", "Alertas automáticas"], autos: ["Automatic reports and routines", "Relatórios e rotinas automáticas", "Informes y rutinas automáticas"]
  };

  // ---------------------------------------------------------------- tarefas (exemplos prontos, identificados como exemplo)
  var T = {
    triage: {
      name: ["AI customer service", "Atendimento com IA", "Atención con IA"],
      desc: ["Paste a message a customer could send you. The AI reads it, understands intent and urgency, and prepares the reply and the next action.", "Cole uma mensagem que um cliente poderia mandar. A IA lê, entende a intenção e a urgência, e prepara a resposta e a próxima ação.", "Pega un mensaje que podría enviarte un cliente. La IA lo lee, entiende la intención y la urgencia, y prepara la respuesta y la siguiente acción."],
      steps: [["Reading the message", "Lendo a mensagem", "Leyendo el mensaje"], ["Detecting intent and urgency", "Detectando intenção e urgência", "Detectando intención y urgencia"], ["Drafting the reply", "Redigindo a resposta", "Redactando la respuesta"], ["Choosing the next action", "Definindo a próxima ação", "Definiendo la siguiente acción"]],
      ex: [["Hi! Do you open on Saturday? I need to reschedule tomorrow's appointment, something came up.", "Oi! Vocês abrem sábado? Preciso remarcar a consulta de amanhã, surgiu um imprevisto.", "¡Hola! ¿Abrís el sábado? Necesito cambiar la cita de mañana, me ha surgido un imprevisto."],
        ["How much is delivery and how long does it take? I need it before Friday.", "Quanto fica o frete e em quantos dias chega? Preciso antes de sexta.", "¿Cuánto cuesta el envío y cuánto tarda? Lo necesito antes del viernes."]],
      out: [
        { intent: "Reschedule appointment", urgency: "high", sentiment: "neutral", language: "English", reply: "Hi! Of course, we can move it. We have Saturday morning and Monday afternoon available. Which one works better for you?", next_action: "Release tomorrow's slot and offer the two options from the calendar.", tags: ["schedule", "reschedule"] },
        { intent: "Remarcar consulta", urgency: "high", sentiment: "neutral", language: "Português", reply: "Oi! Claro, podemos remarcar. Temos horários no sábado de manhã e na segunda à tarde. Qual fica melhor para você?", next_action: "Liberar o horário de amanhã e oferecer as duas opções da agenda.", tags: ["agenda", "remarcação"] },
        { intent: "Cambiar la cita", urgency: "high", sentiment: "neutral", language: "Español", reply: "¡Hola! Claro, podemos cambiarla. Tenemos hueco el sábado por la mañana y el lunes por la tarde. ¿Cuál te viene mejor?", next_action: "Liberar la cita de mañana y ofrecer las dos opciones de la agenda.", tags: ["agenda", "cambio de cita"] }]
    },
    lead: {
      name: ["AI sales copilot", "Copiloto comercial com IA", "Copiloto comercial con IA"],
      desc: ["Describe a lead the way your team would note it. The copilot scores it, explains why and writes the follow-up.", "Descreva um lead como a sua equipe anotaria. O copiloto dá a pontuação, explica o porquê e escreve o follow-up.", "Describe un lead como lo anotaría tu equipo. El copiloto lo puntúa, explica por qué y escribe el seguimiento."],
      steps: [["Reading the lead", "Lendo o lead", "Leyendo el lead"], ["Comparing with buying signals", "Comparando com sinais de compra", "Comparando con señales de compra"], ["Scoring and prioritising", "Pontuando e priorizando", "Puntuando y priorizando"], ["Writing the follow-up", "Escrevendo o follow-up", "Escribiendo el seguimiento"]],
      ex: [["Operations director at a logistics company with 120 employees. Filled in the form asking to automate customer service, wants to start this month and asked for a call.", "Diretor de operações de uma transportadora com 120 funcionários. Preencheu o formulário pedindo automação do atendimento, quer começar este mês e pediu uma ligação.", "Director de operaciones de una empresa logística con 120 empleados. Rellenó el formulario pidiendo automatizar la atención, quiere empezar este mes y pidió una llamada."],
        ["Freelance designer downloaded a guide and opened two emails, no reply yet.", "Designer autônoma baixou um material e abriu dois e-mails, ainda sem resposta.", "Diseñadora autónoma descargó una guía y abrió dos emails, sin respuesta todavía."]],
      out: [
        { score: 88, temperature: "hot", reasons: ["Decision-maker at a 120-person company", "Clear need: customer service automation", "Wants to start this month and asked for a call"], next_step: "Call today and book the diagnostic.", best_channel: "Phone, then WhatsApp", message: "Hi! I saw your request about automating customer service. Can we talk for 20 minutes today or tomorrow to understand your operation?" },
        { score: 88, temperature: "hot", reasons: ["Decisor numa empresa de 120 pessoas", "Necessidade clara: automação do atendimento", "Quer começar este mês e pediu ligação"], next_step: "Ligar hoje e marcar o diagnóstico.", best_channel: "Telefone, depois WhatsApp", message: "Olá! Vi o seu pedido sobre automação do atendimento. Podemos conversar 20 minutos hoje ou amanhã para entender a sua operação?" },
        { score: 88, temperature: "hot", reasons: ["Decisor en una empresa de 120 personas", "Necesidad clara: automatizar la atención", "Quiere empezar este mes y pidió llamada"], next_step: "Llamar hoy y agendar el diagnóstico.", best_channel: "Teléfono, luego WhatsApp", message: "¡Hola! Vi tu solicitud sobre automatizar la atención. ¿Hablamos 20 minutos hoy o mañana para entender tu operación?" }]
    },
    plan: {
      name: ["Automation and AI agents", "Automação e agentes de IA", "Automatización y agentes de IA"],
      desc: ["Describe a task your team repeats. The AI designs the automation and the flow runs right here, step by step.", "Descreva uma tarefa que a sua equipe repete. A IA desenha a automação e o fluxo roda aqui mesmo, etapa por etapa.", "Describe una tarea que tu equipo repite. La IA diseña la automatización y el flujo se ejecuta aquí mismo, paso a paso."],
      steps: [["Understanding the task", "Entendendo a tarefa", "Entendiendo la tarea"], ["Finding the trigger", "Encontrando o gatilho", "Encontrando el disparador"], ["Designing the steps", "Desenhando as etapas", "Diseñando los pasos"], ["Connecting the tools", "Conectando as ferramentas", "Conectando las herramientas"]],
      ex: [["Every day someone copies website form requests into a spreadsheet, emails the customer and warns the sales team on WhatsApp.", "Todo dia alguém copia os pedidos do formulário do site para uma planilha, manda e-mail ao cliente e avisa o comercial no WhatsApp.", "Cada día alguien copia las solicitudes del formulario web a una hoja de cálculo, envía un email al cliente y avisa al equipo comercial por WhatsApp."],
        ["At the end of each month we build the sales report by hand from three spreadsheets.", "Todo fim de mês montamos à mão o relatório de vendas a partir de três planilhas.", "Cada fin de mes montamos a mano el informe de ventas a partir de tres hojas de cálculo."]],
      out: [
        { trigger: { name: "New request on the website", tool: "Website" }, steps: [{ name: "Read and classify", tool: "AI", detail: "Understands the request and the service." }, { name: "Create the record", tool: "CRM", detail: "Contact and deal created, no typing." }, { name: "Reply to the customer", tool: "Email", detail: "Personalised confirmation goes out." }, { name: "Alert the seller", tool: "WhatsApp", detail: "Summary and priority sent to the right person." }, { name: "Update the numbers", tool: "Dashboard", detail: "The funnel shows the new lead." }], outcome: "Every request answered and recorded, with nobody copying data.", human: "The seller decides the proposal." },
        { trigger: { name: "Novo pedido no site", tool: "Site" }, steps: [{ name: "Ler e classificar", tool: "IA", detail: "Entende o pedido e o serviço." }, { name: "Criar o registro", tool: "CRM", detail: "Contato e negócio criados, sem digitar." }, { name: "Responder o cliente", tool: "E-mail", detail: "Confirmação personalizada enviada." }, { name: "Avisar o vendedor", tool: "WhatsApp", detail: "Resumo e prioridade para a pessoa certa." }, { name: "Atualizar os números", tool: "Painel", detail: "O funil mostra o novo lead." }], outcome: "Todo pedido respondido e registrado, sem ninguém copiando dados.", human: "O vendedor decide a proposta." },
        { trigger: { name: "Nueva solicitud en la web", tool: "Web" }, steps: [{ name: "Leer y clasificar", tool: "IA", detail: "Entiende la solicitud y el servicio." }, { name: "Crear el registro", tool: "CRM", detail: "Contacto y oportunidad creados, sin teclear." }, { name: "Responder al cliente", tool: "Email", detail: "Sale una confirmación personalizada." }, { name: "Avisar al comercial", tool: "WhatsApp", detail: "Resumen y prioridad a la persona adecuada." }, { name: "Actualizar los números", tool: "Panel", detail: "El embudo muestra el nuevo lead." }], outcome: "Cada solicitud respondida y registrada, sin que nadie copie datos.", human: "El comercial decide la propuesta." }]
    },
    site: {
      name: ["Websites and landing pages", "Sites e landing pages", "Webs y páginas de captación"],
      desc: ["Describe your business in one or two sentences. The AI proposes the first screen, the page structure and how it appears on Google.", "Descreva o seu negócio em uma ou duas frases. A IA propõe a primeira tela, a estrutura da página e como ela aparece no Google.", "Describe tu negocio en una o dos frases. La IA propone la primera pantalla, la estructura de la página y cómo aparece en Google."],
      steps: [["Understanding the business", "Entendendo o negócio", "Entendiendo el negocio"], ["Defining the main promise", "Definindo a promessa principal", "Definiendo la promesa principal"], ["Structuring the page", "Estruturando a página", "Estructurando la página"], ["Preparing it for Google", "Preparando para o Google", "Preparándola para Google"]],
      ex: [["Dental clinic focused on implants and aligners that wants more appointments from Instagram and Google.", "Clínica odontológica focada em implantes e alinhadores que quer mais agendamentos vindos do Instagram e do Google.", "Clínica dental centrada en implantes y alineadores que quiere más citas desde Instagram y Google."],
        ["Online store of handmade leather bags that sells mostly through Instagram.", "Loja online de bolsas de couro artesanais que vende principalmente pelo Instagram.", "Tienda online de bolsos de piel artesanales que vende sobre todo por Instagram."]],
      out: [
        { headline: "Your new smile, planned with precision", subheadline: "Implants and clear aligners with digital planning and online booking in under a minute.", cta: "Book an assessment", sections: ["Treatments", "How the digital plan works", "Questions about implants and aligners", "Book online"], seo_title: "Implants and Aligners | Dental Clinic", meta_description: "Implants and clear aligners with digital planning. Book your assessment online in under a minute." },
        { headline: "Seu novo sorriso, planejado com precisão", subheadline: "Implantes e alinhadores com planejamento digital e agendamento online em menos de um minuto.", cta: "Agendar avaliação", sections: ["Tratamentos", "Como funciona o planejamento digital", "Dúvidas sobre implantes e alinhadores", "Agende online"], seo_title: "Implantes e Alinhadores | Clínica Odontológica", meta_description: "Implantes e alinhadores com planejamento digital. Agende sua avaliação online em menos de um minuto." },
        { headline: "Tu nueva sonrisa, planificada con precisión", subheadline: "Implantes y alineadores con planificación digital y cita online en menos de un minuto.", cta: "Pedir valoración", sections: ["Tratamientos", "Cómo funciona la planificación digital", "Dudas sobre implantes y alineadores", "Pide cita online"], seo_title: "Implantes y Alineadores | Clínica Dental", meta_description: "Implantes y alineadores con planificación digital. Pide tu valoración online en menos de un minuto." }]
    },
    seo: {
      name: ["SEO, GEO and Google Business Profile", "SEO, GEO e Perfil no Google", "SEO, GEO y Perfil de Google"],
      desc: ["Describe your business and where you serve. The AI builds the search base: title, description, searches to target and the questions Google and AI tools look for.", "Descreva o seu negócio e onde atende. A IA monta a base de busca: título, descrição, buscas para conquistar e as perguntas que o Google e as ferramentas de IA procuram.", "Describe tu negocio y dónde atiendes. La IA monta la base de búsqueda: título, descripción, búsquedas a conquistar y las preguntas que buscan Google y las herramientas de IA."],
      steps: [["Mapping how customers search", "Mapeando como o cliente busca", "Mapeando cómo busca el cliente"], ["Writing title and description", "Escrevendo título e descrição", "Escribiendo título y descripción"], ["Preparing answers for AI", "Preparando respostas para a IA", "Preparando respuestas para la IA"], ["Reviewing the local profile", "Revisando o perfil local", "Revisando el perfil local"]],
      ex: [["Bakery with home delivery and custom cakes for events.", "Confeitaria com entrega em domicílio e bolos personalizados para eventos.", "Pastelería con entrega a domicilio y tartas personalizadas para eventos."],
        ["Accounting firm that serves small businesses and freelancers.", "Escritório de contabilidade que atende pequenas empresas e autônomos.", "Asesoría contable que atiende a pequeñas empresas y autónomos."]],
      out: [
        { seo_title: "Custom Cakes and Bakery with Delivery", meta_description: "Custom cakes for birthdays and events, plus daily bakery treats with home delivery. Order online.", keywords: ["custom cakes near me", "birthday cake delivery", "bakery with delivery", "wedding cake", "cake for events", "order cake online"], faq: [{ q: "How far in advance should I order?", a: "Custom cakes need a few days' notice; the order form shows the earliest date." }, { q: "Do you deliver?", a: "Yes, home delivery within the service area." }, { q: "Can I choose the design?", a: "Yes, send a reference and we adapt it." }], profile_tip: "Add photos of each cake type and answer every review on your Business Profile." },
        { seo_title: "Bolos Personalizados e Confeitaria com Entrega", meta_description: "Bolos personalizados para aniversários e eventos, e doces do dia com entrega em domicílio. Peça online.", keywords: ["bolo personalizado perto de mim", "bolo de aniversário com entrega", "confeitaria com entrega", "bolo de casamento", "bolo para eventos", "encomendar bolo online"], faq: [{ q: "Com quanta antecedência devo encomendar?", a: "Bolos personalizados pedem alguns dias; o formulário mostra a primeira data disponível." }, { q: "Vocês entregam?", a: "Sim, entregamos em domicílio na área atendida." }, { q: "Posso escolher o design?", a: "Sim, envie uma referência e adaptamos." }], profile_tip: "Publique fotos de cada tipo de bolo e responda a todas as avaliações no Perfil da Empresa." },
        { seo_title: "Tartas Personalizadas y Pastelería a Domicilio", meta_description: "Tartas personalizadas para cumpleaños y eventos, y dulces del día con entrega a domicilio. Pide online.", keywords: ["tartas personalizadas cerca de mí", "tarta de cumpleaños a domicilio", "pastelería a domicilio", "tarta de boda", "tartas para eventos", "pedir tarta online"], faq: [{ q: "¿Con cuánta antelación debo pedir?", a: "Las tartas personalizadas necesitan unos días; el formulario muestra la primera fecha libre." }, { q: "¿Hacéis entregas?", a: "Sí, a domicilio dentro de la zona de servicio." }, { q: "¿Puedo elegir el diseño?", a: "Sí, envía una referencia y la adaptamos." }], profile_tip: "Sube fotos de cada tipo de tarta y responde a todas las reseñas en tu Perfil de Empresa." }]
    },
    content: {
      name: ["Brand and content", "Marca e conteúdo", "Marca y contenido"],
      desc: ["Describe your business and audience. The AI proposes the brand voice, content pillars and the first post ideas.", "Descreva o seu negócio e o seu público. A IA propõe a voz da marca, os pilares de conteúdo e as primeiras ideias de posts.", "Describe tu negocio y tu público. La IA propone la voz de marca, los pilares de contenido y las primeras ideas de posts."],
      steps: [["Reading the business", "Lendo o negócio", "Leyendo el negocio"], ["Defining the voice", "Definindo a voz", "Definiendo la voz"], ["Choosing pillars", "Escolhendo pilares", "Eligiendo pilares"], ["Creating post ideas", "Criando ideias de posts", "Creando ideas de posts"]],
      ex: [["Accounting firm that serves tech startups and wants to look modern on Instagram.", "Escritório de contabilidade que atende startups de tecnologia e quer parecer moderno no Instagram.", "Asesoría contable que atiende a startups tecnológicas y quiere parecer moderna en Instagram."],
        ["Pilates studio for women over 40 in a residential neighbourhood.", "Estúdio de pilates para mulheres acima de 40 anos num bairro residencial.", "Estudio de pilates para mujeres de más de 40 años en un barrio residencial."]],
      out: [
        { tone: ["Clear", "Confident", "Modern"], tagline: "Numbers that let you build", pillars: ["Taxes without fear", "Behind the startup", "Founder routines"], posts: [{ format: "carousel", idea: "5 tax mistakes founders make in year one" }, { format: "reels", idea: "What happens to your company's money in a day" }, { format: "post", idea: "Checklist before the first investment round" }] },
        { tone: ["Clara", "Segura", "Moderna"], tagline: "Números que deixam você construir", pillars: ["Impostos sem medo", "Por trás da startup", "Rotina de fundador"], posts: [{ format: "carrossel", idea: "5 erros fiscais de fundadores no primeiro ano" }, { format: "reels", idea: "O que acontece com o dinheiro da empresa em um dia" }, { format: "post", idea: "Checklist antes da primeira rodada de investimento" }] },
        { tone: ["Clara", "Segura", "Moderna"], tagline: "Números que te dejan construir", pillars: ["Impuestos sin miedo", "Detrás de la startup", "Rutina de fundador"], posts: [{ format: "carrusel", idea: "5 errores fiscales de fundadores en el primer año" }, { format: "reels", idea: "Qué pasa con el dinero de la empresa en un día" }, { format: "post", idea: "Checklist antes de la primera ronda de inversión" }] }]
    },
    video: {
      name: ["Video editing", "Edição de vídeos", "Edición de vídeo"],
      desc: ["Describe the footage you already have. The AI builds the edit plan: hook, structure, captions and formats. DASON edits; we don't film.", "Descreva o material que você já gravou. A IA monta o plano de edição: gancho, estrutura, legendas e formatos. A DASON edita; não gravamos.", "Describe el material que ya grabaste. La IA monta el plan de edición: gancho, estructura, subtítulos y formatos. DASON edita; no grabamos."],
      steps: [["Reading the footage", "Lendo o material", "Leyendo el material"], ["Finding the hook", "Encontrando o gancho", "Encontrando el gancho"], ["Cutting the structure", "Cortando a estrutura", "Cortando la estructura"], ["Choosing formats", "Escolhendo formatos", "Eligiendo formatos"]],
      ex: [["I recorded 20 minutes on my phone explaining how we install solar panels, at the warehouse and on a client's roof.", "Gravei 20 minutos no celular explicando como instalamos painéis solares, no galpão e no telhado de um cliente.", "Grabé 20 minutos con el móvil explicando cómo instalamos placas solares, en el almacén y en el tejado de un cliente."],
        ["A 45-minute webinar about personal finance with slides and two speakers.", "Uma live de 45 minutos sobre finanças pessoais com slides e dois apresentadores.", "Un webinar de 45 minutos sobre finanzas personales con diapositivas y dos ponentes."]],
      out: [
        { hook: "Rooftop shot: \"This roof now pays part of the electricity bill.\"", structure: ["Hook on the roof", "The problem: high bills", "Installation in 4 quick cuts", "Result and next step"], captions: "Large, short captions synced to speech; most people watch muted.", formats: ["Reels 9:16 (45 s)", "Feed 4:5", "YouTube 16:9 (3 min)"], cta: "Ask for a free assessment through the link." },
        { hook: "Cena no telhado: \"Este telhado agora paga parte da conta de luz.\"", structure: ["Gancho no telhado", "O problema: conta alta", "Instalação em 4 cortes rápidos", "Resultado e próximo passo"], captions: "Legendas grandes e curtas, sincronizadas com a fala; a maioria assiste sem som.", formats: ["Reels 9:16 (45 s)", "Feed 4:5", "YouTube 16:9 (3 min)"], cta: "Peça uma avaliação gratuita pelo link." },
        { hook: "Toma en el tejado: \"Este tejado ya paga parte de la factura de la luz.\"", structure: ["Gancho en el tejado", "El problema: factura alta", "Instalación en 4 cortes rápidos", "Resultado y siguiente paso"], captions: "Subtítulos grandes y cortos, sincronizados con la voz; la mayoría ve sin sonido.", formats: ["Reels 9:16 (45 s)", "Feed 4:5", "YouTube 16:9 (3 min)"], cta: "Pide una valoración gratuita en el enlace." }]
    },
    kpi: {
      name: ["Custom systems and dashboards", "Sistemas sob medida e painéis", "Sistemas a medida y paneles"],
      desc: ["Describe your operation. The AI defines what your dashboard should show, the alerts and the reports that can run on their own.", "Descreva a sua operação. A IA define o que o seu painel deveria mostrar, os alertas e os relatórios que podem rodar sozinhos.", "Describe tu operación. La IA define qué debería mostrar tu panel, las alertas y los informes que pueden ejecutarse solos."],
      steps: [["Mapping the operation", "Mapeando a operação", "Mapeando la operación"], ["Choosing the indicators", "Escolhendo os indicadores", "Eligiendo los indicadores"], ["Setting alerts", "Configurando alertas", "Configurando alertas"], ["Planning the reports", "Planejando os relatórios", "Planificando los informes"]],
      ex: [["Chain of 4 gyms with memberships, personal training and a small shop.", "Rede de 4 academias com planos mensais, personal trainer e uma pequena loja.", "Cadena de 4 gimnasios con cuotas, entrenamiento personal y una pequeña tienda."],
        ["Distributor of cleaning products with 3 sales reps and 400 active customers.", "Distribuidora de produtos de limpeza com 3 vendedores e 400 clientes ativos.", "Distribuidora de productos de limpieza con 3 comerciales y 400 clientes activos."]],
      out: [
        { kpis: [{ name: "Active members per unit", why: "Shows the real size of each gym." }, { name: "Cancellations this month", why: "Early sign of churn." }, { name: "Check-ins per member", why: "Low use predicts cancellation." }, { name: "Personal training revenue", why: "Most profitable service line." }, { name: "Shop sales by product", why: "What to restock and promote." }], alerts: ["Member with no check-in for 14 days", "Unit below its cancellation average"], automations: ["Weekly report per unit, sent on Monday", "Win-back message to inactive members"] },
        { kpis: [{ name: "Alunos ativos por unidade", why: "Mostra o tamanho real de cada academia." }, { name: "Cancelamentos no mês", why: "Sinal antecipado de evasão." }, { name: "Frequência por aluno", why: "Pouco uso prevê cancelamento." }, { name: "Receita de personal", why: "Linha de serviço mais rentável." }, { name: "Vendas da loja por produto", why: "O que repor e promover." }], alerts: ["Aluno sem treinar há 14 dias", "Unidade acima da média de cancelamentos"], automations: ["Relatório semanal por unidade, na segunda-feira", "Mensagem de retorno para alunos inativos"] },
        { kpis: [{ name: "Socios activos por centro", why: "Muestra el tamaño real de cada gimnasio." }, { name: "Bajas del mes", why: "Señal temprana de abandono." }, { name: "Asistencia por socio", why: "Poco uso anticipa la baja." }, { name: "Ingresos de entrenamiento personal", why: "Línea de servicio más rentable." }, { name: "Ventas de la tienda por producto", why: "Qué reponer y promocionar." }], alerts: ["Socio sin entrenar desde hace 14 días", "Centro por encima de su media de bajas"], automations: ["Informe semanal por centro, el lunes", "Mensaje de reactivación a socios inactivos"] }]
    }
  };
  var SITE = ["yourbusiness.com", "seunegocio.com.br", "tunegocio.es"];
  var HOME = ["triage", "plan", "lead", "site"];
  var TAB = { triage: ["Customer service", "Atendimento", "Atención"], plan: ["Automation", "Automação", "Automatización"], lead: ["Sales copilot", "Copiloto comercial", "Copiloto comercial"], site: ["Website and SEO", "Site e SEO", "Web y SEO"] };

  // ---------------------------------------------------------------- resultados
  function row(label, html) { return '<div class="lab-row"><span class="lab-l">' + e(t(label)) + "</span>" + html + "</div>"; }
  function chips(list) { return '<div class="lab-chips">' + arr(list).map(function (x) { return "<span>" + e(typeof x === "string" ? x : (x.name || x.idea || JSON.stringify(x))) + "</span>"; }).join("") + "</div>"; }
  var R = {
    triage: function (d) {
      var u = K.urgency[d.urgency] ? t(K.urgency[d.urgency]) : d.urgency, s = K.sentiment[d.sentiment] ? t(K.sentiment[d.sentiment]) : d.sentiment;
      var lvl = d.urgency === "high" ? 3 : d.urgency === "medium" ? 2 : 1;
      return '<div class="lab-kv">' +
        '<div><span class="lab-l">' + e(t(L.intent)) + "</span><b>" + e(d.intent) + "</b></div>" +
        '<div><span class="lab-l">' + e(t(L.urgency)) + '</span><b class="lab-meter l' + lvl + '"><i></i><i></i><i></i> ' + e(u) + "</b></div>" +
        '<div><span class="lab-l">' + e(t(L.sentiment)) + "</span><b>" + e(s) + "</b></div>" +
        '<div><span class="lab-l">' + e(t(L.language)) + "</span><b>" + e(d.language) + "</b></div></div>" +
        row(L.reply, '<div class="lab-bubble">' + e(d.reply) + "</div>") +
        row(L.action, '<div class="lab-act-line"><i></i>' + e(d.next_action) + "</div>") + (d.tags ? chips(d.tags) : "");
    },
    lead: function (d) {
      var sc = Math.max(0, Math.min(100, +d.score || 0)), tp = K.temp[d.temperature] ? t(K.temp[d.temperature]) : d.temperature;
      return '<div class="lab-score"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="50" class="trk"/><circle cx="60" cy="60" r="50" class="val" style="--v:' + sc + '"/></svg><div><b class="lab-num" data-to="' + sc + '">' + sc + "</b><small>/100</small></div></div>" +
        '<div class="lab-kv two"><div><span class="lab-l">' + e(t(L.score)) + '</span><b class="lab-temp t-' + e(d.temperature) + '">' + e(tp) + '</b></div><div><span class="lab-l">' + e(t(L.channel)) + "</span><b>" + e(d.best_channel) + "</b></div></div>" +
        row(L.why, "<ul>" + arr(d.reasons).map(function (r) { return "<li>" + e(r) + "</li>"; }).join("") + "</ul>") +
        row(L.next, '<div class="lab-act-line"><i></i>' + e(d.next_step) + "</div>") +
        row(L.follow, '<div class="lab-bubble">' + e(d.message) + "</div>");
    },
    plan: function (d) {
      var tr = d.trigger || {};
      var nodes = [{ name: tr.name, tool: tr.tool, trig: true }].concat(arr(d.steps));
      return '<div class="lab-flow">' + nodes.map(function (n, i) {
        return '<div class="lab-node' + (n.trig ? " trig" : "") + '" style="--i:' + i + '"><span class="lab-tool">' + e(n.trig ? t(L.trigger) + " · " + (n.tool || "") : (n.tool || "")) + "</span><b>" + e(n.name) + "</b>" + (n.detail ? "<small>" + e(n.detail) + "</small>" : "") + "</div>";
      }).join('<span class="lab-wire" aria-hidden="true"><i></i></span>') + "</div>" +
        row(L.outcome, '<div class="lab-act-line"><i></i>' + e(d.outcome) + "</div>") + (d.human ? row(L.human, "<p>" + e(d.human) + "</p>") : "") +
        '<button type="button" class="lab-replay">' + e(t(UI.replay)) + " ↻</button>";
    },
    site: function (d) {
      return '<div class="lab-browser"><div class="lab-bbar"><i></i><i></i><i></i><span>' + e(t(SITE)) + '</span></div><div class="lab-hero"><b>' + e(d.headline) + "</b><p>" + e(d.subheadline) + '</p><span class="lab-btn">' + e(d.cta) + " →</span></div>" +
        '<div class="lab-secs">' + arr(d.sections).map(function (s) { return "<span>" + e(s) + "</span>"; }).join("") + "</div></div>" +
        row(L.google, '<div class="lab-serp"><small>' + e(t(SITE)) + '</small><b>' + e(d.seo_title) + "</b><p>" + e(d.meta_description) + "</p></div>");
    },
    seo: function (d) {
      return row(L.google, '<div class="lab-serp"><small>' + e(t(SITE)) + '</small><b>' + e(d.seo_title) + "</b><p>" + e(d.meta_description) + "</p></div>") +
        row(L.keywords, chips(d.keywords)) +
        row(L.faq, '<div class="lab-faq">' + arr(d.faq).map(function (f) { return "<details><summary>" + e(f.q) + "</summary><p>" + e(f.a) + "</p></details>"; }).join("") + "</div>") +
        (d.profile_tip ? row(L.profile, '<div class="lab-act-line"><i></i>' + e(d.profile_tip) + "</div>") : "");
    },
    content: function (d) {
      return '<div class="lab-tag">“' + e(d.tagline) + "”</div>" + row(L.tone, chips(d.tone)) + row(L.pillars, chips(d.pillars)) +
        row(L.posts, '<div class="lab-posts">' + arr(d.posts).map(function (p, i) { return '<div class="lab-post" style="--i:' + i + '"><span class="lab-tool">' + e(p.format) + "</span><p>" + e(p.idea) + "</p></div>"; }).join("") + "</div>");
    },
    video: function (d) {
      var st = arr(d.structure);
      return row(L.hook, '<div class="lab-bubble">' + e(d.hook) + "</div>") +
        row(L.structure, '<div class="lab-timeline">' + st.map(function (s, i) { return '<span style="--i:' + i + ';flex:' + (i === 0 ? 1 : 2) + '">' + e(s) + "</span>"; }).join("") + "</div>") +
        row(L.captions, "<p>" + e(d.captions) + "</p>") + row(L.formats, chips(d.formats)) + row(L.cta, "<p>" + e(d.cta) + "</p>");
    },
    kpi: function (d) {
      return '<div class="lab-dash">' + arr(d.kpis).map(function (k, i) {
        return '<div class="lab-kpi" style="--i:' + i + '"><b>' + e(k.name) + '</b><svg viewBox="0 0 100 28" aria-hidden="true"><path d="M0 22 C12 20 18 8 30 12 S48 22 58 14 S78 4 100 8" /></svg><small>' + e(k.why) + "</small></div>";
      }).join("") + "</div>" + row(L.alerts, chips(d.alerts)) + row(L.autos, chips(d.automations));
    }
  };

  // ---------------------------------------------------------------- montagem
  function build(box) {
    var key = box.getAttribute("data-lab"), tasks = key === "home" ? HOME : [key];
    if (!T[tasks[0]]) return;
    var card = document.createElement("div"); card.className = "lab-card";
    var tabs = tasks.length > 1 ? '<div class="lab-tabs" role="tablist">' + tasks.map(function (k, i) { return '<button type="button" role="tab" aria-selected="' + (i === 0) + '" data-k="' + k + '"><span>0' + (i + 1) + "</span>" + e(t(TAB[k])) + "</button>"; }).join("") + "</div>" : "";
    card.innerHTML = tabs + '<div class="lab-grid"><div class="lab-in"><p class="lab-k"><i></i>' + e(t(UI.input)) + ' · <span class="lab-tn"></span></p><p class="lab-desc"></p>' +
      '<textarea rows="4" maxlength="700"></textarea><div class="lab-ex"></div><button type="button" class="lab-run"><span>' + e(t(UI.run)) + '</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button><p class="lab-err" role="alert" hidden></p><div class="lab-ts"></div>' +
      '<p class="lab-note">' + e(t(UI.note)) + '</p></div><div class="lab-out" aria-live="polite"><div class="lab-bar"><span class="lab-badge"></span><span class="lab-k2">' + e(t(UI.output)) + '</span></div><ol class="lab-pipe"></ol><div class="lab-res"></div>' +
      '<div class="lab-cta"><button type="button" class="lab-want">' + e(t(UI.want)) + ' →</button><button type="button" class="lab-prop">' + e(t(UI.prop)) + "</button></div></div></div>";
    box.appendChild(card);
    var ta = card.querySelector("textarea"), run = card.querySelector(".lab-run"), pipe = card.querySelector(".lab-pipe"), res = card.querySelector(".lab-res"), badge = card.querySelector(".lab-badge"), err = card.querySelector(".lab-err");
    var cur = tasks[0], busy = false, seen = false;
    function setTask(k, animate) {
      cur = k; var c = T[k];
      card.querySelector(".lab-tn").textContent = t(c.name);
      card.querySelector(".lab-desc").textContent = t(c.desc);
      ta.value = t(c.ex[0]); ta.setAttribute("aria-label", t(c.desc));
      var ex = card.querySelector(".lab-ex"); ex.innerHTML = '<span>' + e(t(UI.try)) + "</span>";
      c.ex.forEach(function (x, i) { var b = document.createElement("button"); b.type = "button"; b.textContent = t(x).slice(0, 46) + (t(x).length > 46 ? "…" : ""); b.title = t(x); b.addEventListener("click", function () { ta.value = t(x); ta.focus(); }); ex.appendChild(b); });
      err.hidden = true;
      show(c.out[I], false, animate);
    }
    function steps(state) {
      var c = T[cur];
      pipe.innerHTML = c.steps.map(function (s, i) { return '<li class="' + (state === "done" ? "ok" : "") + '"><i></i>' + e(t(s)) + "</li>"; }).join("");
    }
    function show(data, live, animate) {
      badge.textContent = t(live ? UI.live : UI.example); badge.classList.toggle("live", !!live);
      var draw = function () {
        steps("done");
        res.innerHTML = R[cur](data); res.classList.remove("lab-fade"); void res.offsetWidth; res.classList.add("lab-fade");
        var rp = res.querySelector(".lab-replay"); if (rp) rp.addEventListener("click", function () { res.classList.remove("lab-fade"); void res.offsetWidth; res.classList.add("lab-fade"); });
        var num = res.querySelector(".lab-num"); if (num && !RM) { var to = +num.dataset.to, st = performance.now(); (function f(n) { var k = Math.min(1, (n - st) / 900); num.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(f); })(st); }
      };
      if (animate && !RM) { fake(draw); } else draw();
    }
    function fake(cb) {
      var lis; steps(""); lis = pipe.querySelectorAll("li"); res.innerHTML = "";
      var i = 0; (function nx() { if (i > 0) lis[i - 1].className = "ok"; if (i < lis.length) { lis[i].className = "run"; i++; setTimeout(nx, 380); } else cb(); })();
    }
    function go() {
      if (busy) return;
      var q = ta.value.trim();
      if (q.length < 8) { err.textContent = t(UI.short); err.hidden = false; return; }
      err.hidden = true; busy = true; run.disabled = true; run.querySelector("span").textContent = t(UI.running);
      steps(""); res.innerHTML = '<div class="lab-skel"><i></i><i></i><i></i></div>';
      var lis = pipe.querySelectorAll("li"), i = 0, done = false;
      (function nx() { if (done) return; if (i > 0 && i < lis.length) lis[i - 1].className = "ok"; if (i < lis.length) { lis[i].className = "run"; i++; setTimeout(nx, 700); } })();
      var D = window.DASON;
      var p = D && D.enabled ? D.demo(cur, q, card.querySelector(".lab-ts")) : Promise.reject(new Error("off"));
      p.then(function (j) {
        done = true;
        if (!j || !j.ok || !j.data) throw new Error((j && j.reason) || "x");
        if (D) D.count("lab-run-" + cur);
        try { document.dispatchEvent(new CustomEvent("dason-lab-run")); } catch (x) {}
        show(j.data, true, false);
      }).catch(function () {
        done = true; steps("done"); show(T[cur].out[I], false, false);
        err.textContent = t(UI.busy); err.hidden = false;
      }).then(function () { busy = false; run.disabled = false; run.querySelector("span").textContent = t(UI.run); });
    }
    run.addEventListener("click", go);
    ta.addEventListener("keydown", function (ev) { if ((ev.ctrlKey || ev.metaKey) && ev.key === "Enter") go(); });
    card.querySelector(".lab-want").addEventListener("click", function () {
      var q = t(UI.ask).replace("%s", t(T[cur].name));
      if (window.DASON) window.DASON.ask(q); else location.href = "index.html#contact";
    });
    var NEED = { triage: "AI agent", plan: "AI agent", lead: "CRM", site: "Website", seo: "Content", content: "Design", video: "Video", kpi: "System" };
    card.querySelector(".lab-prop").addEventListener("click", function () {
      if (window.DASON) window.DASON.count("lab-to-proposal-" + cur);
      var msg = t(UI.pmsg).replace("%s", t(T[cur].name)).replace("%t", ta.value.trim().slice(0, 400));
      var f = document.getElementById("fMsg"), n = document.getElementById("fNeed");
      if (f && n) {
        n.value = NEED[cur] || ""; f.value = msg; var m = document.getElementById("fMore"); if (m) m.open = true;
        var c = document.getElementById("contact"); if (c) c.scrollIntoView({ behavior: RM ? "auto" : "smooth", block: "start" });
        setTimeout(function () { var x = document.getElementById("fName"); if (x) x.focus({ preventScroll: true }); }, RM ? 0 : 600);
      } else {
        try { localStorage.setItem("dason-diag", JSON.stringify({ need: NEED[cur] || "", msg: msg })); } catch (x) {}
        location.href = "index.html#contact";
      }
    });
    card.querySelectorAll(".lab-tabs button").forEach(function (b) {
      b.addEventListener("click", function () {
        if (busy) return;
        card.querySelectorAll(".lab-tabs button").forEach(function (x) { x.setAttribute("aria-selected", String(x === b)); });
        setTask(b.dataset.k, true);
      });
    });
    setTask(cur, false);
    res.innerHTML = ""; steps("");
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting && !seen) { seen = true; io.disconnect(); show(T[cur].out[I], false, true); } }, { threshold: .25 });
      io.observe(card);
    } else show(T[cur].out[I], false, false);
  }
  boxes.forEach(build);
})();
