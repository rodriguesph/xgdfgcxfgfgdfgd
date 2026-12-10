---
name: aula-interativa
description: Transforma um assunto, documento ou projeto em uma aula/e-book interativo de uma página HTML, com explicações curtas, figuras, quizzes e progresso salvo. Use para "me ensina X", "transforma isso num curso", e-book interativo, material de aula, quiz temático (ex.: quiz do Mundo Potter).
fonte: Reels @natmoraesd (skill "teach" = github.com/mattpocock/skills/skills/productivity/teach, MIT, de544d8) e @rtera.techlab ("Codebase to Course", instagram.com/reel/DfkRdSYjBAF; github.com/zarazhangrui/codebase-to-course, sem licença: nada copiado) · versão nossa escrita do zero
---

# Aula interativa

## Passo a passo
1. **Missão:** pergunte (ou deduza) para quem é, o que a pessoa deve saber fazer no fim e o nível.
   Salve em `MISSAO.md`.
2. **Roteiro:** 4 a 8 aulas curtas. Cada aula: 1 ideia, 1 exemplo concreto, 1 figura ou
   interação, 2–3 perguntas de quiz com explicação da resposta.
3. **Página:** um único `index.html` (sem build), com:
   - navegação por aula e barra de progresso (salva em `localStorage`);
   - quiz com feedback na hora;
   - gráfico/figura simples em SVG ou canvas quando ajudar;
   - funciona no celular.
4. **Revisão:** rode `design-sem-cara-de-ia` e `humanizador-pt` no texto.
5. **Continuidade:** registre em `MISSAO.md` qual aula foi feita, para continuar na próxima sessão.

## Exemplo
Entrada: "me ensina juros compostos" → 6 aulas, a 1ª com gráfico de barras de R$ 1.000 rendendo
1% ao mês e o quiz "o que rende mais em 10 anos?".

Referência de estilo que já temos: o e-book `index.html` (Medidas de Associação em Epidemiologia) na raiz deste repositório.

## Alternativa: a original
A "teach" mostrada no Reels é do Matt Pocock (vem no plugin `mattpocock-skills`, ver `kit-programacao`).
Ela ensina dentro do próprio projeto, com MISSAO e registro de aprendizado. Para figuras exploráveis
dentro da aula, use `anatomia-interativa`.
