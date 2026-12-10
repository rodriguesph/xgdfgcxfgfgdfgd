---
name: mapa-do-projeto
description: Gera um mapa mental/grafo interativo de um projeto (código, documentos, PDFs, imagens) com o Graphify, para o Claude parar de se perder e gastar menos limite. Use quando o usuário pedir "mapa do projeto", "mapa mental", "entender esse repositório", ou antes de mexer num projeto grande que ainda não foi mapeado.
fonte: Reels @rtera.techlab (instagram.com/reel/DfkRdSYjBAF) · github.com/Graphify-Labs/graphify (Apache-2.0) · pacote PyPI "graphifyy"
---

# Mapa do projeto (Graphify)

## Instalar (uma vez por máquina/sessão)

```bash
pip install graphifyy        # atenção: dois "y" — o nome oficial no PyPI
graphify install             # registra a skill /graphify no Claude Code
```

## Usar

1. Na pasta do projeto: `/graphify .` (ou `graphify .` no terminal).
2. Ele cria um grafo e um `graph.html` clicável: cada bolinha é um conceito/arquivo, as cores são
   os subsistemas, as ligações são marcadas como `EXTRACTED` (está escrito na fonte) ou `INFERRED`.
3. Depois, para perguntas sobre o projeto, **consulte o grafo antes de abrir arquivos** — é isso
   que economiza limite.
4. Abra o `graph.html` no navegador para ver o mapa. Para mostrar ao usuário, envie o arquivo.

## Observações

- Código é analisado localmente, sem IA. Documentos, PDFs, imagens e vídeos usam o modelo do
  próprio assistente.
- Para um mapa mental de **ideias** (não de projeto), por exemplo o universo do Mundo Potter: escreva
  a estrutura em tópicos Markdown e gere um HTML com markmap (`npx markmap-cli mapa.md`).
