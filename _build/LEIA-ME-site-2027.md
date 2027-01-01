# LEIA-ME | Site DASON 2027 (atualizado em 23/12/2026, 3ª revisão)

**Estado:** PUBLICADO em dasontech.dev em 22/12/2026 (Cloudflare, projeto dason-site; reserva no GitHub Pages).

## Como funciona
- Repositório: github.com/dandaraluciol/dasonmedia (branch main). O código-fonte fica em `_build/`. Nunca editar o HTML à mão.
- `python3 _build/build.py` gera PT na raiz, `/en/` e `/es/`.
- `python3 _build/build.py --preview PASTA` gera a prévia (caminhos relativos, formulário simulado).
- `python3 _build/build.py --cloudflare PASTA` gera a versão para a Cloudflare: endereços sem `.html`, redirecionamentos 301 (`_redirects`) e cabeçalhos de segurança (`_headers`). Configuração em `_build/wrangler.jsonc`.
- Textos e preços: `content.py`. Demonstrações: `demos.py`. Jurídico: `legal.py`. Estilo: `site.css`. Interações: `site.js`. Assistente: `assistant.js/.css`. Ícones: `make_icons.py` a partir de `d.svg`.
- Publicar: gerar com `--cloudflare`, copiar para `site/` na branch `cloudflare` e enviar essa branch PRIMEIRO; depois enviar a `main` (é ela que dispara a publicação na Cloudflare).
- Testes: `test_pages.py`, `test_flows.py`, `test_demos.py`.

## Decisões da 2ª revisão
- Letra manuscrita Square Peg só em "Bem-vindo à" e "Vamos começar?". Títulos em Instrument Sans; itálico Instrument Serif só na palavra de destaque e na marca.
- Abertura e "Onde seu negócio precisa avançar?": 3D em tempo real (`_build/3d.js`, three.js), segue o cursor em todas as direções. Sem placa gráfica, mostra imagem fixa com inclinação. Telas em `assets/r/t/`. Teste sem placa: `window.DASON_FORCE3D=1`.
- Uma única empresa fictícia, "Casa Ateliê", em todas as demonstrações, sempre identificada como fictícia.
- Seção "O que fica combinado desde o início" removida. Informação institucional só na página Sobre.
- Preços aprovados pela Dandara em 22/12/2026 e incluídos na página Soluções. Qualquer valor novo exige aprovação por escrito.
- `LIVE = False` em `build.py` oculta os links para felicitapilates.com.br enquanto o domínio estiver fora do ar. Trocar para `True` quando voltar.

## 3ª revisão (23/12): portfólio, SEO e GEO
- Projetos: caso Felicitá com telas do site mais recente e comparador do Instagram (`.cmp`, antes/depois, textos em `content.py`). O depois é uma representação do perfil proposto e mantém os 70 seguidores. No antes, o destaque com pessoa de terceiros está desfocado.
- Favicon: endereço fixo, sem `?v=` (o número mudava a cada publicação e atrapalhava o Google). Não voltar a usar `?v=` nele.
- Dados estruturados: nomes alternativos, redes, descrição que diferencia de empresas de nome parecido, catálogo de serviços com preço inicial, perguntas e respostas na página Sobre. `llms.txt` gerado pelo build.
- `sitemap.xml`: a data de cada página só muda quando o conteúdo muda (`_build/lastmod.json`, versionar junto).
- Endereços da primeira versão do site redirecionam para a página equivalente (tabela OLD em `build.py`).
- Google: reindexação de `/`, `/en/` e `/es/` pedida e sitemap reenviado em 23/12/2026.

## Evolução de 26/12/2026 (publicada em 26/12/2026)
- Início: seção "O que muda na sua rotina" com sete setores (`SECT` em `content.py`). São exemplos de aplicação, nunca projetos realizados. O botão de cada setor preenche a solução e a atividade no formulário (`?s=` e `?seg=`).
- Soluções: "O que cada valor cobre" (`cost`), "Mensalidade opcional" e custos de terceiros por solução (`EXT`). Preços não mudaram.
- Sobre: "Segurança e responsabilidade" (`#seguranca`). Cada frase vem das Condições de Contratação, da Privacidade ou dos Direitos autorais: mudar os dois juntos.
- Contato e confirmação: o que acontece depois do envio, "dias úteis" sem número de horas. No celular o formulário vem antes da explicação.
- Decisão definitiva: sem fundadores, equipe, rostos ou biografias da DASON no site.
- Etiquetas "Projeto real" e "Demonstração, dados fictícios".
- Corrigido: na versão Cloudflare, o botão das páginas de solução perdia a solução escolhida.
- Imagens fixas do 3D: geradas da própria cena por `make_stills.py` (640, 1280, 1920 e 2560 px).
- Telas do Felicitá: sempre fotografadas por `make_case_shots.py` (versão `v3`), nunca ampliadas. Três famílias: `-d-` computador, `-t-` tela de computador vista no celular (letras maiores) e `-m-` celular. O navegador escolhe o tamanho certo.
- Instagram: `instagram-antes.webp` é o print original (961 px), sem ampliação nem filtro. O "depois" é uma representação.
- Não usar rotação 3D em CSS (perspective, rotateX, rotateY) sobre telas ou demonstrações: o navegador redesenha a imagem e ela perde nitidez. O movimento das molduras anda em pixels inteiros.
- Nunca ampliar, recriar ou filtrar imagem real para esconder baixa qualidade: pedir o arquivo original.

- Hospedagem dos sites incluída na mensalidade (confirmado pela Dandara em 26/12/2026). Sem mensalidade, é contratada à parte. Domínio, licenças e consumo: custo de terceiros.
- Privacidade e Aviso legal: hospedagem corrigida para Cloudflare, com reserva no GitHub Pages.
- Ao trocar uma imagem de `assets/r/` ou `assets/cases/`, mudar também o nome do arquivo: o navegador guarda as imagens por 30 dias.

## Assistente de IA (Cloudflare Worker `dason-api`)
- O texto que ele conhece fica na constante `KB` do Worker (painel da Cloudflare, Edit code). Cópia em `_build/assistente-base.txt`. Preço, mensalidade ou processo mudou no site? Mudar os dois.
- 26/12/2026: versão 4a56bd37. Plano anual retirado a pedido da Dandara. Trocada a tabela antiga por porte pelos preços aprovados em 22/12; hospedagem incluída na mensalidade dos sites; licenças e consumo como custo de terceiros; sete etapas. Para voltar atrás: versão e2874ad8, em Deployments.

## Processo em sete etapas (24/12)
- Página inicial (PT, EN, ES): diagnóstico gratuito, proposta personalizada, contrato, pagamento, briefing, construção e operação (`STEPS` em `content.py`). Mesma sequência do destaque "Contratar" no Instagram: mudar os dois juntos.

## Hospedagem: Cloudflare desde 22/12/2026
- dasontech.dev está na Cloudflare (plano Free). Nameservers na conta Hostinger da Dandara: `archer.ns.cloudflare.com` e `cass.ns.cloudflare.com`. O domínio continua registrado na Hostinger (vence em 20/11/2027).
- O site é servido pelo projeto `dason-site`, pela rota `dasontech.dev/*`. Em falha, a rota segue para o GitHub Pages, que fica como reserva: não desligar.
- Registros A e www em "Proxied"; registros de e-mail sempre em "DNS only". Regra de redirecionamento: www para o endereço principal.
- Endereços sem `.html`; os antigos redirecionam.
- Para voltar atrás: remover a rota ou devolver os nameservers `solar` e `lunar.dns-parking.com`.

## Pendências
- Google Analytics: conta DASON (login dandaraluciol), ID G-KV01H1KR00, só mede após consentimento; recebendo dados. Falta marcar `generate_lead` como evento principal (em 23/12 ainda não aparecia na lista; o Google leva até 24 h). Compartilhamento de dados com o Google e medição automática de formulários desligados.
- Perfil DASON TECH no Sortlist mostra Madrid. Dandara autorizou corrigir conforme o site; falta entrar com a conta que criou o perfil.
- Formulário testado e e-mail recebido (confirmado pela Dandara). Endereço do Felicitá: número 03 (confirmado). felicitapilates.com.br no ar e links ativados em 24/12 (`LIVE=True` em `build.py`).
- Dados e imagens dos outros dois projetos; endereço completo para o Aviso legal; revisão jurídica e tributária.

## Cases (27/12/2026, aguardando envio)
- `projects` virou a página principal de cases: um card por case (mockup, segmento, uma linha, soluções e "Ver projeto completo"). Com menos de 3 cases aparece o card "O próximo case pode ser o seu", que leva ao contato. Nunca preencher com projetos inventados.
- Cada case tem página própria em `projects/<slug>` (PT, EN, ES): contexto, "Implementado no negócio" (etiqueta "Projeto real"), Instagram como bônus, "Demonstrações do ecossistema" em abas (etiqueta "Demonstração, dados fictícios") e "Todos os cases".
- Novo case: acrescentar um dicionário em `_build/cases.py` (textos em T(pt,en,es)) e as imagens em `assets/cases/`, geradas por `make_case_shots.py` (no dicionário vai só o nome base, como `felicita-site`). Vídeos: preencher `videos` com src, poster e título; a seção só aparece quando houver vídeo.
- Demonstrações interativas do Felicitá em `demo/felicita/` (sistema, `aluna/` e `raio-x/`), com noindex. Fora do Claude usam respostas roteirizadas. O build copia `demo/` para a prévia e para a Cloudflare.
- A página inicial mostra até 3 cards de cases e o link "Todos os cases".

## Três momentos e Site Essencial (aprovado pela Dandara em 26/12/2026)
- Começar, Crescer e Escalar: faixa "Por onde começar" na página Soluções (`MOM` em `content.py`). Os preços anteriores não mudaram.
- Site Essencial (`ESS` e `PRICE["ess"]`): R$ 1.190 / 240 €, mensalidade opcional R$ 120 / 25 €. Página adicional R$ 350 / 70 € (até 3 no total), agenda R$ 490 / 100 €. Perfil da Empresa no Google (`PRICE["gbp"]`): R$ 590 / 120 €.
- Escopo fechado: textos do cliente, estrutura padronizada, 1 rodada de ajustes (também em Contratação e em Alterações e Revisões), 30 dias para falhas.
- Crédito de R$ 500 no site completo em até 6 meses depois da entrega: só no Brasil. Valor em euros não aprovado.
- Formulário: opção "Site Essencial" (`?s=essential`) e faixas "Até R$ 2 mil" e "Até 400 €".

## Portfólio com três cases (28/12/2026, publicado em 28/12/2026)
- Cases: `felicita`, `beatriz-galdino` e `dr-alvaro-cabral`, em PT, EN e ES. Conteúdo em `_build/cases.py`.
- Quando o domínio de um cliente estiver no ar: em `cases.py`, preencher `site="https://..."` do case e trocar `kinds=["dev"]` por `["real"]`. O botão "Visitar o site" aparece sozinho no lugar de "endereço em breve".
- Case com `film` usa a página nova (`case_page2`): filme, direção visual, em funcionamento, parte interativa (`LIVE`), estrutura, processo e "no seu negócio". `th` guarda as cores do cliente; a moldura continua DASON.
- Vídeos: gravados dos próprios sites com `make_case_records.py` (relógio controlado, sem alterar os sites), comprimidos por `make_case_films.py`. Só baixam ao aparecer na tela, têm botão de pausa e não tocam sozinhos para quem pede menos movimento. Trocou um vídeo? Subir `VID_V`.
- Corpo 3D do Dr. Álvaro ao vivo no case: motor em `assets/cases/alvaro/`, carregado só ao tocar em "Explorar em 3D".
- Privacidade: registro profissional, cidade, endereço, telefone e preços ficam ocultos na captura. Não usar telas com esses dados.
- Antes de publicar: autorização por escrito da Beatriz e do Dr. Álvaro (o próprio site da DASON promete isso na página Sobre).

## Área comercial e calculadora (30/12/2026, publicado em 30/12/2026)
- Tudo em `_build/offers.py`: opções, comparativo, adicionais, regras e textos (PT, EN, ES). Preços em (reais, euros). Item sem `b` nem `m` = "sob avaliação", nunca somado.
- Aprovado pela Dandara em 30/12/2026: Site Profissional R$ 4.900 / 890 € (antigo "site até 5 páginas"); Site Premium R$ 12.900 / 2.340 € (era 11.900; valor novo aprovado no mesmo dia, com recurso interativo e análise de 30 dias), mensalidade opcional R$ 490 / 90 €; adicionais; Base Digital R$ 6.800; Atendimento Inteligente R$ 10.490 / 1.980 € com landing page; blog só como estrutura; Essencial com GEO básico e configuração do domínio; assinatura discreta da DASON no rodapé de TODOS os sites.
- Desenho em `build.py` (`offer`, `calc`), comportamento em `site.js` ("calculadora"), estilo no fim de `site.css`.
- O projeto montado vai para o formulário por `sessionStorage` (`dason-quote`, citado na página de Cookies) e chega em português no pedido. Com projeto montado, a mensagem é opcional.
- Teste: `python3 _build/test_offers.py URL/` sobre uma prévia (`--preview`).
- Preço mudou? Mudar em `offers.py`, em `PRICE` (`content.py`) e em `assistente-base.txt` (e no `KB` do Worker).
- Ao publicar: atualizar também a constante `KB` do Worker com `assistente-base.txt`.

## Revisão comercial (30/12/2026, publicado em 30/12/2026)
- Linguagem: benefício primeiro. Nome claro em `n`, termo técnico em `tec` (`SVC`). Explicações ao toque: `GLOSS` em `offers.py`, aplicadas sozinhas por `gloss()` na Home, em Soluções e nos serviços (fora de títulos, links e botões).
- Níveis: cartões com até 4 benefícios, "Tudo do ... e mais", destaque só no meio. Sem efeito de atração: as três opções são boas. Comparação em cinco perguntas (`five`); tabela completa recolhida (`cmp`).
- Novos itens aprovados: roteiro de perguntas (Essencial); contatos gerados e revisão do Perfil (Profissional); recurso interativo próprio e análise em 30 dias com uma rodada de melhorias (Premium).
- Home: calculadora em quatro passos (`wizard`) logo após a abertura, no lugar de "Onde seu negócio precisa avançar?"; seção "Por que a DASON" (`WHY`).
- 3D ao vivo retirado da Home: a cena é a mesma, em imagem, com movimento leve. `3d.js` fica só para `make_stills.py`; não é mais publicado (apagar `assets/3d.js` do site ao publicar).
- A criar antes da primeira venda: o roteiro de perguntas do Site Essencial.
- Argumento de valor (`VALUE` em `offers.py`): cada opção tem `w` ("Escolha se"), `y` (por que custa isso) e `k` ("ganho|como"). Aparece nos cartões, no passo 2 e no resumo da calculadora. As contas são reais: Profissional = preço dividido por 5 páginas; Premium comparado à soma dos mesmos itens avulsos (R$ 13.010 / 2.440 €). Mudou preço? Refazer essas contas.

## Evolução da experiência (30/12/2026, publicado em 30/12/2026)
- Home, nesta ordem: abertura, três frentes, calculadora, trabalho real, "Use agora", por que a DASON, quatro momentos, perguntas, contato. Funções em `build.py`: `hero`, `fronts`, `wizard`, `works`, `trynow`, `why`, `process`. Textos: `HERO`, `NEED`, `LIVE`, `PROC`, `CALC` em `content.py`.
- Abertura: projetos reais dos três clientes (telas `v3`), sem 3D e sem a animação de boas-vindas. O botão principal é sempre o diagnóstico.
- Casa Ateliê saiu da Home e da página de Sites. Continua só como demonstração rápida nas outras quatro páginas de serviço, identificada como fictícia.
- "Use agora": o assistente real do site (`data-ask` abre com a pergunta) e o protótipo em `/demo/felicita/`.
- Página nova `calculator` ("Quanto custa"), no menu, no rodapé, no sitemap e no llms.txt.
- Preços: fonte única em `offers.py`. As listas (`PRICE`) são atualizadas pelo build, que avisa quando algo muda. `PACKP` (combinações) e `assistente-base.txt` continuam manuais.
- Case Felicitá: desafio, solução, transformação, entrega (`story`, `ba`, `deli` em `cases.py`). O topo só tem telas do site real; protótipos ficam no fim, em "O que o estúdio pode ter depois".
- Testes: `test_offers.py URL/` (calculadora) e `test_site.py URL/ PASTA_CLOUDFLARE axe.min.js` (SEO, links, idiomas, layout, acessibilidade).
- Lighthouse local em 30/12, Home no celular: 97 antes, 100 depois; LCP 2,4 s para 1,1 s; 580 KB para 381 KB. Não foi possível medir o site publicado nem os cabeçalhos no ar a partir desta sessão: conferir depois de publicar.
- Ao publicar: apagar `assets/3d.js` e as imagens `assets/r/h-*`, `hm-*`, `n1-*`, `n2-*`, `n3-*` e `assets/r/t/`, que não são mais usadas; pedir reindexação de `/` e `/calculator` (PT, EN, ES).

## Soluções em ofertas independentes (30/12/2026, publicado em 30/12/2026)
- Home aprovada pela Dandara e CONGELADA: não alterar layout, textos, animações, imagens nem estrutura. Conferido: HTML idêntico (PT, EN, ES) e imagem idêntica pixel a pixel antes e depois desta etapa.
- Três ofertas, cada uma com página, três níveis, comparação, adicionais e calculadora: `website-design` (sites institucionais), `landing-pages` e `online-stores` (páginas novas). Tudo em `_build/presence.py`. A Home e "Quanto custa" seguem lendo `OF["website-design"]` de `offers.py`.
- PREÇOS PENDENTES (nunca inventar): Landing page Essencial e Premium, Loja Essencial e Premium. Aparecem como "Sob proposta". Para ativar: trocar `PEND` por `(reais, euros)` em `presence.py`, a mensalidade em `m`, e atualizar `assistente-base.txt`. Os escopos desses quatro níveis também aguardam validação dela.
- Já aprovados e mantidos: landing R$ 2.500 / 490 € (agora "Profissional"); loja R$ 7.900 / 1.490 € (agora "Profissional", com até 50 produtos).
- Sistemas e painéis: nunca teve preço (`noprice` em `offers.py`, decisão de 22/12); o campo saía vazio. Agora mostra "Sob proposta" e do que o valor depende (`WHYQ`).
- Pagamento: Pix ou cartão em até 12x (limite correto, confirmado pela Dandara em 31/12); atualizado também em Pagamentos (`legal.py`) e no assistente.
- Calculadora das páginas: `calc2` em `build.py`; grade única (subgrid); linha de pontos no lugar das folhas (`.c-d.lin`). Mesma lógica de soma em `site.js`. Projeto montado na Home com landing page ou loja abre na página certa.
- Teste: `test_offers.py` (126 verificações) e `test_site.py` (85 páginas).

## Revisão comercial e de preços (30/12/2026, publicado em 30/12/2026)
- Os preços que estavam pendentes foram definidos por recomendação, a pedido da Dandara. Nenhum preço que ela já tinha aprovado mudou, com UMA exceção: a combinação Estrutura Comercial passou de R$ 25.100 / 4.690 € para R$ 17.200 / 3.120 €, porque agora as partes têm preço e a soma é essa.
- Onde mudar: Home em `offers.py`; páginas de Soluções e "Quanto custa" em `presence.py` (`PG`, `V2`). Combinações e "Escalar" são calculadas (`COMBO`). `test_prices.py PASTA` confere todas as páginas e o assistente.
- Home sincronizada em 30/12 com aprovação da Dandara: calculadora com os 7 objetivos e os mesmos preços das outras páginas; menu com Sites, Landing pages e Lojas separados. Visual igual.
- Cartões: cada nível tem um papel (apresentar, convencer, participar da venda). Regra: a opção de entrada nunca é tratada como inferior.
- Jurídico: frase do plano anual retirada de Pagamentos e de Contratação (não é oferecido); 1 rodada de ajustes em todas as opções Essenciais.
- Assistente: texto novo testado com a IA real (11 perguntas, PT/EN/ES) e gravado na Cloudflare como versão NÃO ATIVA do Worker `dason-api`: `6a120120-b608-48cc-a584-5d2897962f76`. A versão no ar continua `4a56bd37` (de 26/12, sem o Site Essencial). AO PUBLICAR o site, ativar a versão nova: Workers, dason-api, Deployments, "Deploy version" (100%). Para voltar atrás, ativar a 4a56bd37. Cada resposta gasta cerca de 55 neurons (cota gratuita: 10.000 por dia).
- Preços APROVADOS pela Dandara em 30/12/2026, incluindo Estrutura Comercial R$ 17.200 / 3.120 €.
- Anotações internas (custos, horas, impostos, margem) NUNCA ficam neste repositório, que é público: só na pasta do Projeto, em `claude/LEIA-ME-site-2027.md`.

## Entregáveis e pacotes
`_build/deliver.py` é a fonte dos entregáveis: `_K` (os 5 primeiros aparecem no cartão e no resumo da calculadora e da Home; o resto em "Ver tudo que está incluído"), `OUT` (o que fica fora) e `BD` (pacotes Crescimento e Ecossistema: a soma e a economia são calculadas a partir dos preços publicados). Mudou algo? Atualize também `assistente-base.txt` e o `KB` do Worker. `test_prices.py` recusa pacote mais caro que a soma.

## Home mais objetiva e portfólio em crescimento (31/12/2026)
- Home, nesta ordem: abertura, três frentes, calculadora, projetos, por que a DASON, quatro momentos, formas de pagamento, perguntas, contato. "Não precisa imaginar. Use agora" (`trynow`, `LIVE`) foi retirada a pedido da Dandara: não recriar.
- Formas de pagamento na Home: `paystrip` em `build.py`, textos em `PAYH` (`presence.py`). Brasil: Pix e cartão em até 12x. Portugal: só transferência, via Wise, Revolut ou solução compatível (a Wise não libera recebimento por cartão a empresa registrada no Brasil). Mudou a condição? Conferir também `PAY` e `TX` (`presence.py`), `legal.py`, `assistente-base.txt` e o `KB` do Worker.
- Portfólio: um cartão só (`pcard`) na Home, em Sites e em Projetos. A Home mostra os primeiros `HOME_N`; Projetos mostra todos. Projeto novo = um dicionário em `CASES` e as imagens de `make_case_shots.py`. Nunca escrever quantos projetos existem.
- Felicitá: retirados os protótipos com dados fictícios e a pasta `demo/felicita` (os endereços antigos levam ao case). Beatriz Galdino: no ar em biagaldinonutri.com.br.

## Portfólio atualizado: Felicitá, Dr. Álvaro e Creche Rosa de Sarón (01/01/2027, AGUARDANDO "publicar")
- Correção de 31/12: os protótipos do Felicitá voltaram (agente, CRM, copiloto, automações, painéis, app da aluna, integrações e raio-x). O que sai é só a expressão "dados fictícios". Regra: não retirar protótipos.
- Protótipos em `/demo/felicita-pilates/` (endereço novo: o antigo ficou com redirecionamento 301 guardado nos navegadores), com a identidade do site atual.
- Imagens novas: prefixos `fel-`, `alv-`, `rosa-`. Geradas por `_build/make_case_2027.py` e `make_case_films.py`, a partir das versões atuais dos sites. Instagram "Hoje": `make_instagram.py`.
- Cases com `pages` mostram a seção "As páginas". `live` é opcional. `fit` em `th` ajusta o enquadramento da capa.
- Etiqueta `dev` = "Domínio em desenvolvimento" (Dr. Álvaro e Creche). Domínio no ar: preencher `site` e deixar `kinds=["real"]`.
- Case da Beatriz: não alterar.


## Reformulação de 01/01/2027 (PUBLICADA em 01/01/2027)

- `sistema.css`: camada de ritmo, tipografia, divisores, botões, movimento, menu de soluções e chamada fixa. Entra depois de `site.css`; `vitrine.css` entra por último. O build junta os três em `assets/site.css`.
- `vitrine.py`: demonstrações por segmento. CRM (clínica, escola, imobiliária, distribuidora), cinco agentes de IA, copiloto, três automações, três painéis e a landing page comentada. Tudo sob a etiqueta "Demonstração".
- `cases_mais.py`: tipografia, decisões, o que foi construído e a próxima solução possível de cada case. "prox" é sempre rotulado como possibilidade.
- `rhythm()` em build.py: duas seções seguidas da mesma cor dividem um só respiro e ganham a linha fina.
- Etiquetas dos projetos: "Site" e "Projeto real". A situação do domínio aparece uma vez, em "O que foi construído"; some quando `site` é preenchido em cases.py.
- `beyond()`: bloco "Precisa de algo além disso?" em todas as páginas de serviço (textos em `BEY`, presence.py).
- O bônus de Instagram saiu do case Felicitá.

### Segunda rodada (PUBLICADA em 01/01/2027)
- `direcao.css` (último da soma): escala de cinzas da marca, formas `.orn` (ponto, círculo, linha), setas em círculo, três tons de botão, perguntas em cartões, rodapé fechado pelo nome, palcos `.stg` alinhados ao título.
- `rhythm()` alterna os tons (t50, t100, t200, t800) e coloca uma forma por seção.
- Conceitos demonstrativos, um por empresa (`prox` em cases_mais.py): app da aluna (Felicitá), Assistente do plano (`demo/beatriz-galdino`), Mapa da dor (`demo/alvaro-cabral`), Jardim de matrículas (`demo/rosa-de-saron`). Aparecem no case e, como exemplo, nas páginas de serviço (`concepts()`).
- Felicitá mostra só o app da aluna (`/demo/felicita-pilates/aluna/`), a pedido da Dandara. Os endereços dos outros protótipos levam ao case.
- Gravação de tela do Felicitá: `fel-abertura`, feita do site atual por make_case_2027.py.

## 01/01/2027, à tarde: política de IA, SEO e GEO
- Política de IA: "informações de exemplo" (aprovado pela Dandara). Descrição do case Felicitá sem citar CRM.
- IndexNow: a chave pública é o arquivo `ecd0...txt` na raiz, gerado pelo build. Serve para avisar o Bing das páginas que mudaram.
- `assistente-base.txt`: creche e conceitos demonstrativos. Igual à constante `KB` do Worker (versão db3e5148).
- `llms.txt` é entregue em UTF-8 por regra em `_headers`.

## Botão do WhatsApp (01/01/2027, aguardando o "publicar" da Dandara)
- Número em `WAPP` e botão em `wapp()` (`build.py`); textos e mensagem em `WAT` (`content.py`); estilo em `contato.css`; `waFit` em `site.js` mede o botão da IA para os dois ficarem lado a lado.
- Par invertido do botão da IA: prata com selo preto. Computador: mesma linha da IA e da chamada fixa (que se afastou 50 px). Até 820 px: só o ícone, acima da IA.
- Sai de cena com menu aberto, conversa da IA, aviso de cookies (até 1400 px), convite do Instagram (até 820 px) e na calculadora da Home (a partir de 901 px, como a IA).
- Nas páginas de solução a mensagem leva o nome da solução; nas demais termina em "Tenho interesse em:" para a pessoa completar.
- Política de Privacidade (`WPP` em `legal.py`) e `assistente-base.txt` citam o WhatsApp. Ao publicar, atualizar também a constante `KB` do Worker.
- Cliques no Analytics: `cta_click` com `cta = whatsapp`, só com consentimento.
