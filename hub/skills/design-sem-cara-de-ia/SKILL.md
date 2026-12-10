---
name: design-sem-cara-de-ia
description: Evita e corrige páginas, landing pages, e-books e telas com "cara de IA" (gradiente roxo, cards iguais, emoji em tudo, espaçamento torto). Use ao criar ou revisar qualquer HTML/visual antes de publicar, ou quando o usuário disser "tá genérico", "tá com cara de template".
fonte: Reels @fernandobiagioni.ia (instagram.com/reel/DgvjrHqRRgW) e @falandonerd (instagram.com/reel/DgONdfoBTwz) · github.com/pbakaus/impeccable (Apache-2.0) · github.com/Leonxlnx/taste-skill (MIT) · github.com/Nutlope/hallmark (MIT)
---

# Design sem cara de IA

## Antes de desenhar (direção)
1. Defina **uma** direção de arte em 1 frase (ex.: "revista impressa, papel creme, serifa grande").
2. Paleta de no máximo 1 cor de destaque + neutros. Nada de gradiente roxo/azul padrão.
3. Tipografia: 1 fonte de títulos com personalidade + 1 de texto. Escala clara (ex.: 48/28/18/15).
4. Espaçamento em múltiplos de 8. Alinhamento consistente. Menos cards, mais hierarquia.
5. Emoji só se fizer parte da marca.

## Depois de desenhar (revisão automática)
```bash
npx impeccable detect pagina.html        # ou uma pasta, ou uma URL
```
Corrija o que ele apontar e rode de novo. Para instalar as skills completas: `npx impeccable install`
(Impeccable) e `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"` (Taste; precisa de Node 22+ e Chrome/Chromium).

## Checklist manual (sem ferramenta)
- [ ] Tem algo específico do cliente/tema que um template não teria?
- [ ] Os espaçamentos entre seções são iguais? Margens batem?
- [ ] Contraste do texto ok (texto cinza claro em fundo branco é erro comum)?
- [ ] Ficou bom no celular (largura 390 px)? Tire um print com Playwright e olhe.
