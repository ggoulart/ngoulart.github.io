# Neimar Goulart Advocacia

Site do escritório do Dr. Neimar Goulart (OAB/RS 113.326), advocacia em Direito Previdenciário e Sucessões em Porto Alegre.

Publicado em **https://neimargoulart.adv.br** via GitHub Pages, a partir da branch `main`.

## Estrutura

| Arquivo | O que é |
|---|---|
| `index.html` | A página inteira: HTML, CSS e o pequeno script do Google Analytics, sem build nem dependências locais |
| `images/` | Fotos usadas na página (`neimar-retrato.jpg` no início, `neimar-poltrona.jpg` na seção sobre o Dr. Neimar), em 2400px |
| `artigos.html` | Página de artigos. A lista entre `ARTIGOS:INICIO` e `ARTIGOS:FIM` é gerada automaticamente, não edite à mão |
| `scripts/atualizar_artigos.py` | Lê o feed do Substack (`neimargoulart.substack.com`) e atualiza a lista em `artigos.html` |
| `.github/workflows/artigos.yml` | Automação no GitHub Actions, hoje **sem agendamento**: o Substack bloqueia (HTTP 403) os servidores do GitHub. Para atualizar a lista, rode `python3 scripts/atualizar_artigos.py` no seu computador e faça commit e push do `artigos.html` |
| `images/*.webp` | Versões leves das fotos em vários tamanhos; o navegador escolhe a adequada à tela (`srcset`). Ao trocar uma foto, gere de novo com `cwebp` |
| `favicon.ico`, `favicon-32.png`, `apple-touch-icon.png` | Ícone "NG" da aba do navegador e da tela inicial do celular |
| `og-image.jpg` | Imagem (1200×630) que aparece quando o link do site é compartilhado no WhatsApp e em redes sociais |
| `robots.txt`, `sitemap.xml` | Indicam ao Google as páginas do site. Ao criar uma página nova, inclua-a no `sitemap.xml` |
| `CNAME` | Domínio próprio usado pelo GitHub Pages |
| `assets/images/` | Fotos originais do Dr. Neimar em alta resolução (`capa1.jpg` e `sobre.jpg`, de onde saíram as de `images/`), as versões comprimidas `_low` e a foto `capa2.jpg`. A página não usa esta pasta diretamente |

## Seções da página

Início → "Você se reconhece?" → Áreas de atuação → Como funciona → Dr. Neimar → Perguntas frequentes → Contato.

## Serviços externos

- **Google Fonts:** DM Serif Display (títulos) e Inter (texto)
- **Google Analytics:** tag `G-WPZMNR2FK9`
- **WhatsApp:** os botões de contato abrem `wa.me/5551996034029`

## Como editar e publicar

1. Edite o `index.html` e abra no navegador para conferir. Teste também em largura de celular: no Chrome, abra o DevTools e use o modo dispositivo (Cmd+Shift+M). As regras específicas de celular ficam no `<head>`, dentro de `@media(max-width:600px)`.
2. Faça commit e push na `main`. O GitHub Pages publica em 1 a 2 minutos.

O conteúdo segue o Provimento 205/2021 da OAB: o site tem caráter informativo, sem promessa de resultado nem depoimentos de clientes.
