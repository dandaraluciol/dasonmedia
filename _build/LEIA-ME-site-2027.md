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

## Portfólio com três cases (28/12/2026, pronto e AGUARDANDO "publicar")
- Cases: `felicita`, `beatriz-galdino` e `dr-alvaro-cabral`, em PT, EN e ES. Conteúdo em `_build/cases.py`.
- Quando o domínio de um cliente estiver no ar: em `cases.py`, preencher `site="https://..."` do case e trocar `kinds=["dev"]` por `["real"]`. O botão "Visitar o site" aparece sozinho no lugar de "endereço em breve".
- Case com `film` usa a página nova (`case_page2`): filme, direção visual, em funcionamento, parte interativa (`LIVE`), estrutura, processo e "no seu negócio". `th` guarda as cores do cliente; a moldura continua DASON.
- Vídeos: gravados dos próprios sites com `make_case_records.py` (relógio controlado, sem alterar os sites), comprimidos por `make_case_films.py`. Só baixam ao aparecer na tela, têm botão de pausa e não tocam sozinhos para quem pede menos movimento. Trocou um vídeo? Subir `VID_V`.
- Corpo 3D do Dr. Álvaro ao vivo no case: motor em `assets/cases/alvaro/`, carregado só ao tocar em "Explorar em 3D".
- Privacidade: registro profissional, cidade, endereço, telefone e preços ficam ocultos na captura. Não usar telas com esses dados.
- Antes de publicar: autorização por escrito da Beatriz e do Dr. Álvaro (o próprio site da DASON promete isso na página Sobre).
