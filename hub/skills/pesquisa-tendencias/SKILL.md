---
name: pesquisa-tendencias
description: Pesquisa o que as pessoas estão falando sobre um tema nos últimos 30 dias (Reddit, YouTube, TikTok, X, web) e devolve os assuntos quentes, as dúvidas mais repetidas e frases reais do público. Use para ideias de pauta, calendário de conteúdo, validar nicho, ou "o que está bombando sobre X".
fonte: Reels @natmoraesd (instagram.com/reel/DgtIrINxefC) · github.com/mvanhorn/last30days-skill (MIT)
---

# Pesquisa de tendências (últimos 30 dias)

## Instalar
Siga o README de github.com/mvanhorn/last30days-skill (instala a skill `/last30days`). Todas as
chaves de API são opcionais; sem nenhuma, funciona só com web + Reddit + YouTube.

**Rede:** nesta nuvem cada site precisa estar liberado no ambiente (reddit.com, youtube.com,
tiktok.com…). Se a ferramenta for bloqueada, use a busca na web (WebSearch) como plano B e avise.

## Saída esperada (sempre neste formato)
1. **Assunto do mês** — o que mais aparece, com números (posts, views).
2. **Top 5 dúvidas reais** do público, com uma citação curta de cada.
3. **3 ideias de conteúdo** derivadas (gancho + formato: Reels/carrossel/story).
4. Fontes (links).

Passe o resultado pelo `humanizador-pt` antes de virar post.
