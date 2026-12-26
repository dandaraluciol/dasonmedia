# Documentos legais: texto-base do commit 8ce5214 (aprovado em 18/12/2026) + mudanças exigidas por cookies, medição e novo formulário.
import re, subprocess
SLUGS = ["legal","terms","contracting","payments","changes","refunds","privacy","cookies","intellectual-property","ai-use","legal-notice"]
P = ["", "en/", "es/"]
def base(i, slug, repo):
    t = subprocess.check_output(["git","-C",repo,"show",f"8ce5214:{P[i]}{slug}.html"]).decode()
    h1 = re.search(r"<h1>(.*?)</h1>", t).group(1); desc = re.search(r'name="description" content="([^"]*)"', t).group(1)
    a = t[t.find('<article class="doc">')+21:t.find("</article>")]
    return h1, desc, a
UPD = ["Última atualização: 22 de dezembro de 2026","Last updated: 22 December 2026","Última actualización: 22 de diciembre de 2026"]
def sub(a, x, y):
    assert x in a, x[:70]
    return a.replace(x, y)
PRIV = [
 [("porte da empresa, a frente de que precisa (presença, vendas ou operação) e a descrição do desafio.","a solução de interesse, a descrição da necessidade e, se você quiser informar, a faixa de investimento. Se você chegou por um link de campanha, o nome da campanha acompanha o pedido."),
  (" Quando você usa as demonstrações do Laboratório DASON, o texto que digita é processado da mesma forma, apenas para gerar o resultado, e não é guardado; não inclua dados pessoais ali.",""),
  ("Não usamos ferramentas de estatística de visitas nem de rastreamento.","Se você permitir no aviso de cookies, o Google Analytics 4 registra páginas vistas, cliques, tipo de dispositivo, região aproximada e origem da visita. Sem a sua permissão, ele não é carregado. Não enviamos ao Google o conteúdo do formulário."),
  ("Quando a lei exigir consentimento, pedimos separadamente e você pode retirá-lo.","Para medir visitas e melhorar as páginas, somente com o seu consentimento (LGPD art. 7º, I; RGPD art. 6(1)(a)), que você pode retirar a qualquer momento em \"Preferências de cookies\", no rodapé."),
  ("e-mail (Hostinger),","e-mail (Hostinger), medição de visitas, se você permitir (Google Analytics),"),
  ("Você pode pedir que apaguemos os seus dados antes,","Dados de medição de visitas: pelo prazo configurado no Google Analytics, de no máximo 14 meses. Você pode pedir que apaguemos os seus dados antes,"),
  ("Este site usa fontes próprias, então abrir uma página não compartilha dados com o Google.","Este site usa fontes próprias e não carrega nada do Google antes da sua permissão."),
  ("Este site não define cookies: veja a nossa","Os cookies e os dados guardados no navegador estão na nossa")],
 [("company size, the area you need (presence, sales or operation) and the description of your challenge.","the solution of interest, the description of your need and, if you choose to give it, the investment range. If you arrived through a campaign link, the campaign name goes with the request."),
  (" When you use the DASON Lab demonstrations, the text you type is processed the same way only to generate the result and is not stored; please do not include personal data there.",""),
  ("We use no visit statistics or tracking tools.","If you allow it in the cookie notice, Google Analytics 4 records pages viewed, clicks, device type, approximate region and visit source. Without your permission, it is not loaded. We do not send form content to Google."),
  ("Where the law requires consent, we ask for it separately and you may withdraw it.","To measure visits and improve the pages, only with your consent (LGPD Art. 7, I; GDPR Art. 6(1)(a)), which you can withdraw at any time under \"Cookie preferences\" in the footer."),
  ("email (Hostinger),","email (Hostinger), visit measurement, if you allow it (Google Analytics),"),
  ("You can ask us to delete your data earlier,","Visit measurement data: for the period set in Google Analytics, 14 months at most. You can ask us to delete your data earlier,"),
  ("This site serves its own fonts, so opening a page shares no data with Google.","This site serves its own fonts and loads nothing from Google before you allow it."),
  ("This site sets no cookies: see our","Cookies and data kept in the browser are described in our")],
 [("tamaño de la empresa, el frente que necesitas (presencia, ventas u operación) y la descripción del reto.","la solución de interés, la descripción de la necesidad y, si quieres indicarlo, el rango de inversión. Si llegaste por un enlace de campaña, el nombre de la campaña acompaña la solicitud."),
  (" Cuando usas las demostraciones del Laboratorio DASON, el texto que escribes se procesa de la misma forma, solo para generar el resultado, y no se guarda; no incluyas datos personales ahí.",""),
  ("No usamos herramientas de estadísticas de visitas ni de seguimiento.","Si lo permites en el aviso de cookies, Google Analytics 4 registra páginas vistas, clics, tipo de dispositivo, región aproximada y origen de la visita. Sin tu permiso, no se carga. No enviamos a Google el contenido del formulario."),
  ("Cuando la ley exija consentimiento, lo pedimos por separado y puedes retirarlo.","Para medir visitas y mejorar las páginas, solo con tu consentimiento (LGPD art. 7, I; RGPD art. 6(1)(a)), que puedes retirar en cualquier momento en \"Preferencias de cookies\", en el pie de página."),
  ("email (Hostinger),","email (Hostinger), medición de visitas, si lo permites (Google Analytics),"),
  ("Puedes pedirnos que eliminemos tus datos antes,","Datos de medición de visitas: durante el plazo configurado en Google Analytics, de 14 meses como máximo. Puedes pedirnos que eliminemos tus datos antes,"),
  ("Este sitio usa fuentes propias, así que abrir una página no comparte datos con Google.","Este sitio usa fuentes propias y no carga nada de Google antes de tu permiso."),
  ("Este sitio no instala cookies: consulta nuestra","Las cookies y los datos guardados en el navegador están en nuestra")]]
AI = [[("O Assistente DASON e o Laboratório DASON deste site são sistemas de IA construídos","O Assistente DASON deste site é um sistema de IA construído"),(" Os resultados do Laboratório são demonstrações geradas na hora e não são guardados."," As demonstrações das páginas de soluções são simulações com dados fictícios e não usam IA.")],
 [("The DASON Assistant and the DASON Lab on this site are AI systems built","The DASON Assistant on this site is an AI system built"),(" Lab results are demonstrations generated on the spot and are not stored."," The demos on the solution pages are simulations with fictional data and do not use AI.")],
 [("El Asistente DASON y el Laboratorio DASON de este sitio son sistemas de IA construidos","El Asistente DASON de este sitio es un sistema de IA construido"),(" Los resultados del Laboratorio son demostraciones generadas al momento y no se guardan."," Las demostraciones de las páginas de soluciones son simulaciones con datos ficticios y no usan IA.")]]
N=[0]
def tbl(head, rows):
    N[0]+=1
    return '<div class="tw" tabindex="0" role="region" aria-label="%s"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (["Cookies: 1","Cookies: 2"][(N[0]-1)%2], "".join(f'<th scope="col">{h}</th>' for h in head), "".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in rows))
COOK = [
 "<h2>1. Resumo</h2><p>O site funciona só com o que é necessário. A medição de visitas é opcional, vem desligada e só é carregada se você aceitar. Não usamos cookies de publicidade.</p><h2>2. O que é necessário</h2><p>Estes itens ficam no armazenamento do seu navegador, não identificam você e não são enviados a terceiros. A base legal é o legítimo interesse em oferecer o que você pediu (LGPD art. 7º, IX).</p>"
 + tbl(["Nome","Para que serve","Duração","Fornecedor"],[["dason-consent","Lembrar a sua escolha sobre cookies","180 dias","DASON"],["dason-market","Lembrar a moeda dos preços, se você trocar","Até você apagar","DASON"],["dason-in, dason-seen","Não repetir a abertura do site","Aba atual; até você apagar","DASON"],["dason-ig","Não repetir o convite do Instagram","30 dias","DASON"],["dason-ai","Manter a conversa com o assistente entre páginas","Até fechar a aba","DASON"],["dason-lead","Confirmar o envio do formulário","Até abrir a página de confirmação","DASON"],["Cloudflare Turnstile","Separar pessoas de spam ao usar o assistente ou enviar o formulário","Definida pela Cloudflare","Cloudflare"]])
 + "<h2>3. O que depende da sua permissão</h2><p>A base legal é o seu consentimento (LGPD art. 7º, I; RGPD art. 6(1)(a)).</p>"
 + tbl(["Nome","Para que serve","Duração","Fornecedor"],[["_ga","Distinguir visitantes para contar visitas","13 meses","Google"],["_ga_*","Manter o estado da sessão de medição","13 meses","Google"],["dason-utm","Lembrar a campanha de origem até o envio do formulário","Até fechar a aba","DASON"]])
 + '<p>Os recursos de publicidade do Google Analytics ficam desligados. O Google pode tratar os dados fora do Brasil e do Espaço Econômico Europeu, como explica a nossa <a href="/privacy.html">Política de Privacidade</a>.</p><h2>4. Como mudar de ideia</h2><p>Use "Preferências de cookies", no rodapé de qualquer página. Se você retirar a permissão, a medição para e os cookies _ga são apagados. Você também pode limpar tudo nas configurações do navegador. Perguntamos de novo depois de 180 dias.</p><h2>5. Contato</h2><p>Dúvidas sobre esta política: <a href="mailto:contato@dasontech.dev">contato@dasontech.dev</a>.</p>',
 "<h2>1. Summary</h2><p>The site works with only what is necessary. Visit measurement is optional, off by default and loaded only if you accept. We do not use advertising cookies.</p><h2>2. What is necessary</h2><p>These items stay in your browser storage, do not identify you and are not sent to third parties. The legal basis is the legitimate interest in providing what you asked for (LGPD Art. 7, IX).</p>"
 + tbl(["Name","Purpose","Duration","Provider"],[["dason-consent","Remember your cookie choice","180 days","DASON"],["dason-market","Remember the price currency, if you change it","Until you clear it","DASON"],["dason-in, dason-seen","Avoid repeating the opening animation","Current tab; until you clear it","DASON"],["dason-ig","Avoid repeating the Instagram invitation","30 days","DASON"],["dason-ai","Keep the assistant conversation between pages","Until you close the tab","DASON"],["dason-lead","Confirm that the form was sent","Until the confirmation page opens","DASON"],["Cloudflare Turnstile","Tell people from spam when you use the assistant or send the form","Set by Cloudflare","Cloudflare"]])
 + "<h2>3. What depends on your permission</h2><p>The legal basis is your consent (LGPD Art. 7, I; GDPR Art. 6(1)(a)).</p>"
 + tbl(["Name","Purpose","Duration","Provider"],[["_ga","Distinguish visitors to count visits","13 months","Google"],["_ga_*","Keep the measurement session state","13 months","Google"],["dason-utm","Remember the source campaign until the form is sent","Until you close the tab","DASON"]])
 + '<p>Google Analytics advertising features are turned off. Google may process data outside Brazil and the European Economic Area, as explained in our <a href="/en/privacy.html">Privacy Policy</a>.</p><h2>4. How to change your mind</h2><p>Use "Cookie preferences" in the footer of any page. If you withdraw permission, measurement stops and the _ga cookies are deleted. You can also clear everything in your browser settings. We ask again after 180 days.</p><h2>5. Contact</h2><p>Questions about this policy: <a href="mailto:contato@dasontech.dev">contato@dasontech.dev</a>.</p>',
 "<h2>1. Resumen</h2><p>El sitio funciona solo con lo necesario. La medición de visitas es opcional, viene desactivada y solo se carga si la aceptas. No usamos cookies de publicidad.</p><h2>2. Lo necesario</h2><p>Estos elementos quedan en el almacenamiento de tu navegador, no te identifican y no se envían a terceros. La base legal es el interés legítimo en ofrecer lo que pediste (LGPD art. 7, IX).</p>"
 + tbl(["Nombre","Para qué sirve","Duración","Proveedor"],[["dason-consent","Recordar tu elección sobre cookies","180 días","DASON"],["dason-market","Recordar la moneda de los precios, si la cambias","Hasta que lo borres","DASON"],["dason-in, dason-seen","No repetir la apertura del sitio","Pestaña actual; hasta que lo borres","DASON"],["dason-ig","No repetir la invitación de Instagram","30 días","DASON"],["dason-ai","Mantener la conversación con el asistente entre páginas","Hasta cerrar la pestaña","DASON"],["dason-lead","Confirmar el envío del formulario","Hasta abrir la página de confirmación","DASON"],["Cloudflare Turnstile","Distinguir personas de spam al usar el asistente o enviar el formulario","Definida por Cloudflare","Cloudflare"]])
 + "<h2>3. Lo que depende de tu permiso</h2><p>La base legal es tu consentimiento (LGPD art. 7, I; RGPD art. 6(1)(a)).</p>"
 + tbl(["Nombre","Para qué sirve","Duración","Proveedor"],[["_ga","Distinguir visitantes para contar visitas","13 meses","Google"],["_ga_*","Mantener el estado de la sesión de medición","13 meses","Google"],["dason-utm","Recordar la campaña de origen hasta el envío del formulario","Hasta cerrar la pestaña","DASON"]])
 + '<p>Las funciones de publicidad de Google Analytics están desactivadas. Google puede tratar los datos fuera de Brasil y del Espacio Económico Europeo, como explica nuestra <a href="/es/privacy.html">Política de Privacidad</a>.</p><h2>4. Cómo cambiar de opinión</h2><p>Usa "Preferencias de cookies", en el pie de cualquier página. Si retiras el permiso, la medición se detiene y las cookies _ga se eliminan. También puedes borrar todo en la configuración del navegador. Volvemos a preguntar después de 180 días.</p><h2>5. Contacto</h2><p>Dudas sobre esta política: <a href="mailto:contato@dasontech.dev">contato@dasontech.dev</a>.</p>']
# Hospedagem: Cloudflare desde 22/12/2026, com o GitHub Pages como reserva (correção autorizada pela Dandara em 26/12/2026)
UPD2 = ["Última atualização: 26 de dezembro de 2026","Last updated: 26 December 2026","Última actualización: 26 de diciembre de 2026"]
HOST = {"privacy":[("hospedagem do site (GitHub Pages)","hospedagem do site (Cloudflare, com reserva no GitHub Pages)"),("website hosting (GitHub Pages)","website hosting (Cloudflare, with GitHub Pages as a backup)"),("alojamiento web (GitHub Pages)","alojamiento web (Cloudflare, con GitHub Pages como respaldo)")],
 "legal-notice":[("O site fica hospedado no GitHub Pages,","O site fica hospedado na Cloudflare, com reserva no GitHub Pages;"),("The site is hosted on GitHub Pages,","The site is hosted on Cloudflare, with GitHub Pages as a backup;"),("El sitio está alojado en GitHub Pages,","El sitio está alojado en Cloudflare, con GitHub Pages como respaldo;")]}
def doc(i, slug, repo):
    h1, desc, a = _doc(i, slug, repo)
    if slug in HOST: a = re.sub(r'(<p class="upd">).*?(</p>)', r'\g<1>'+UPD2[i]+r'\2', sub(a, *HOST[slug][i]), count=1)
    return h1, desc, a
def _doc(i, slug, repo):
    h1, desc, a = base(i, slug, repo)
    if slug == "privacy":
        for x, y in PRIV[i]: a = sub(a, x, y)
        # parágrafo único e longo vira itens legíveis (mesmo texto)
        a = re.sub(r"(<h2>2\..*?</h2>)<p>(.*?)</p>", lambda m: m.group(1)+"".join(f"<p>{s}</p>" for s in re.split(r"(?<=\.) (?=(?:Quando você|When you|Cuando |No site:|On the site:|En el sitio:))", m.group(2))), a, count=1, flags=re.S)
    if slug == "ai-use":
        for x, y in AI[i]: a = sub(a, x, y)
    if slug == "cookies": a = '<p class="upd"></p>' + COOK[i]
    if slug in ("privacy","ai-use","cookies"): a = re.sub(r'(<p class="upd">).*?(</p>)', r'\g<1>'+UPD[i]+r'\2', a, count=1)
    a = re.sub(r'href="(/(?:en/|es/)?)diagnostic\.html"', r'href="\1contact.html"', a)
    return h1, desc, a
