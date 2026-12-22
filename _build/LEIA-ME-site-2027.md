# LEIA-ME | Site DASON 2027 (atualizado em 22/12/2026, 2ª revisão)

**Estado:** PUBLICADO em dasontech.dev em 22/12/2026 (GitHub Pages, branch main).

## Como funciona
- Repositório: github.com/dandaraluciol/dasonmedia (branch main). O código-fonte fica em `_build/`. Nunca editar o HTML à mão.
- `python3 _build/build.py` gera PT na raiz, `/en/` e `/es/`.
- `python3 _build/build.py --preview PASTA` gera a prévia (caminhos relativos, formulário simulado).
- `python3 _build/build.py --cloudflare PASTA` gera a versão para a Cloudflare: endereços sem `.html`, redirecionamentos 301 (`_redirects`) e cabeçalhos de segurança (`_headers`). Configuração em `_build/wrangler.jsonc`.
- Textos e preços: `content.py`. Demonstrações: `demos.py`. Jurídico: `legal.py`. Estilo: `site.css`. Interações: `site.js`. Assistente: `assistant.js/.css`. Ícones: `make_icons.py` a partir de `d.svg`.
- Testes: `test_pages.py`, `test_flows.py`, `test_demos.py`.

## Decisões da 2ª revisão
- Letra manuscrita Square Peg só em "Bem-vindo à" e "Vamos começar?". Títulos em Instrument Sans; itálico Instrument Serif só na palavra de destaque e na marca.
- Abertura e "Onde seu negócio precisa avançar?": 3D em tempo real (`_build/3d.js`, three.js), segue o cursor em todas as direções. Sem placa gráfica, mostra imagem fixa com inclinação. Telas em `assets/r/t/`. Teste sem placa: `window.DASON_FORCE3D=1`.
- Uma única empresa fictícia, "Casa Ateliê", em todas as demonstrações, sempre identificada como fictícia.
- Seção "O que fica combinado desde o início" removida. Informação institucional só na página Sobre.
- Preços aprovados pela Dandara em 22/12/2026 e incluídos na página Soluções. Qualquer valor novo exige aprovação por escrito.
- `LIVE = False` em `build.py` oculta os links para felicitapilates.com.br enquanto o domínio estiver fora do ar. Trocar para `True` quando voltar.

## Pendências
- Google Analytics: conta DASON criada em 22/12/2026 (login dandaraluciol), ID G-KV01H1KR00, só mede após consentimento; recebendo dados. Falta marcar `generate_lead` como evento principal depois do primeiro pedido real. Compartilhamento de dados com o Google desligado; medição automática de formulários desligada para não duplicar.
- Hospedagem: versão pronta na branch `cloudflare`. Falta permitir o repositório dasonmedia no aplicativo da Cloudflare no GitHub, criar o projeto `dason-site`, testar, copiar o DNS e trocar os nameservers na conta Hostinger dona do domínio. Não desligar o GitHub antes.
- felicitapilates.com.br sem registro A nem www no DNS (22/12/2026).
- Dados e imagens dos outros dois projetos; antes e depois do Instagram do Felicitá; endereço completo para o Aviso legal; revisão jurídica e tributária.
