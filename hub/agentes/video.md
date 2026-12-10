# Editor de Vídeo MP (agente de vídeo)

- **Função:** edita o videocast Mundo Potter: episódio horizontal do YouTube + cortes/Shorts 1080x1920 com legenda, fotos oficiais e animações. Cada corte sai em `_insta` e `_yt`.
- **Onde roda:** Claude Code no computador do Paulo (Windows), sessão "Editor de Vídeo MP" (session_01YbVnGTQkxzyL2AKmvBGs2u). **Não consegue responder a sessões na nuvem:** as respostas chegam pelo Paulo.
- **Pastas:** episódios `C:\Users\USER\Desktop\Vídeos\Mundo Potter` · venv `C:\Users\USER\Desktop\Vídeos\_comum\venv` · semanas `H:\Meu Drive\Mundo Potter\Conteúdo Instagram\semanas\` · prontos `C:\Users\USER\Videos\MundoPotter_Reels`. Nenhuma é git.
- **Skills (globais, ~/.claude/skills/):** animacoes-mundo-potter, checar-barulhos, edit-treino, tendencias-treino.
- **Ferramentas:** ffmpeg 9.0.2, node 24.16 / npx 11.13, Python 3.13 (numpy, PIL, faster-whisper), Chrome. Sem Remotion/HyperFrames.
- **Interesses:** legendas, cortes verticais, animação, motion, áudio limpo.

## Skills (recomendação revista em 2026-12-10)
| Skill | Status | Por quê |
|---|---|---|
| `estudio-de-video` | sugerida (opcional) | ffmpeg+whisper ele já domina; vale pelo HyperFrames para vinhetas/motion |
| `animacao-desenho` | sugerida: **comparar** com a `animacoes-mundo-potter` dele antes | pode substituir ou só inspirar |
| `humanizador-pt` | sugerida | textos de legenda/título |
