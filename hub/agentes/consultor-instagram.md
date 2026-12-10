# Consultor de Instagram — Lumera

- **Função:** Instagram da Lumera (@lumera.educa, em criação): consultoria de inovação educacional para gestores, redes, IES e professores. Tom: autoridade acessível, prático, sem promessa de resultado.
- **Onde roda:** Claude Code no computador do Paulo, sessão "Instagram consultoria briefing" (session_01YbVnGR1MFGaqcnVAwfRiNK). Não responde a sessões na nuvem.
- **Pasta:** `H:\Meu Drive\Paulo\Novos negócios\Lumera\Conteúdo Instagram` (Google Drive, Windows 11, não é git).
- **Estrutura:** sem `.claude/skills/`; 12 agentes em `.claude/agents/` (caçador de virais, pesquisador, analista, roteirista, designer de carrosséis, designer, editor de vídeo, revisor, guardião da marca, publicador, anfitrião do Instagram, networker) + comando `/semana`. Já tem caderno de voz, banco de ganchos e roteirista próprios.
- **Ferramentas:** Python 3.13, Node 24 / npx 11, Chrome, ffmpeg 9, faster-whisper.

## Skills (recomendação revista em 2026-12-10)
O próprio agente avaliou que não há ganho em trocar o que já existe. Respeitado.
| Skill | Status | Por quê |
|---|---|---|
| `terceiros/instagram-agent` | **recusada por ora** | em inglês e sobrepõe ganchos/roteirista/voz que a Lumera já tem |
| `humanizador-pt` | sugerida (é em português) | para o revisor e o guardião da marca |
| `terceiros/marketing-psychology` | opcional | adaptar à voz da Lumera antes de usar |
| `pesquisa-tendencias` | opcional: comparar com o caçador de virais | |
