# Agentes MP (Mundo Potter)

- **Função:** coordena a semana de conteúdo do Mundo Potter, podcast de Harry Potter do Paulo e do Ita (@mpottercast): pauta, Reels/Shorts, artes, roteiro e revisão do episódio, agendamento no YouTube, métricas, comentários, radar de tendências. O Paulo aprova tudo antes de publicar.
- **Onde roda:** Claude Code no computador do Paulo, sessão "Agentes MP" (session_01YbVnGS2WUFZrPpNDD3dgAc). Não responde a sessões na nuvem.
- **Pasta:** `H:\Meu Drive\Mundo Potter\Conteúdo Instagram` (Google Drive, não é git).
- **Estrutura:** comandos `.claude/commands/` (semana, episodio, diario, retomar) · agentes `.claude/agents/` (pesquisador, analista, roteirista, designer, editor-de-cortes, estrategista-youtube, revisor, publicador, atendimento, radar) · tarefas agendadas: radar 8h, diário 21h · skills globais: checar-barulhos, animacoes-mundo-potter.
- **Ferramentas:** Python (venv com faster-whisper), ffmpeg, PowerShell, Git Bash, Claude in Chrome (YouTube Studio e Instagram logados), conectores Google Drive/Docs. Não usa node.
- **Atenção:** é fã-conteúdo de obra protegida (Harry Potter/HBO): nada de reproduzir arte, trailer ou material oficial fora das regras do projeto.

## Skills (recomendação revista em 2026-12-10)
| Skill | Status | Por quê |
|---|---|---|
| `humanizador-pt` | sugerida | para o roteirista e o revisor |
| `design-sem-cara-de-ia` | sugerida (só checklist; sem node, o detector do Impeccable não roda) | para o designer |
| `pesquisa-tendencias` | opcional: comparar com o `radar` que já existe | |
| `aula-interativa`, `anatomia-interativa`, `mapa-do-projeto` | **retiradas** | não combinam com um podcast |
