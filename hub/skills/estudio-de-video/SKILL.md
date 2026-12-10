---
name: estudio-de-video
description: Transforma o Claude em estúdio de vídeo feito com código. Escolhe entre HyperFrames (HTML → MP4), Remotion (React) e FFmpeg + Whisper (cortes e legendas) conforme o pedido. Use para Reels/Shorts animados, vídeo de produto, motion design, legendas automáticas, cortes de vídeo longo ou intro/vinheta.
fonte: Reels @falandonerd (instagram.com/reel/DgONdfoBTwz) e @fabiojaniolima (instagram.com/reel/DfMyyGHPjG0) · github.com/heygen-com/hyperframes (Apache-2.0) · remotion.dev (licença própria: grátis para pessoa física e empresa pequena, paga acima disso)
---

# Estúdio de vídeo

## Qual ferramenta usar

| Pedido | Ferramenta |
|---|---|
| Vídeo animado do zero (texto, motion, vinheta, post animado) | **HyperFrames**: escreve HTML e gera MP4. É a mais simples. |
| Projeto de vídeo grande, reaproveitável, com dados (ex.: série de vídeos com o mesmo molde) | **Remotion** (React) |
| Cortar vídeo, juntar, trocar formato para 9:16, comprimir, extrair áudio | **FFmpeg** |
| Legenda automática / transcrição | **Whisper** (faster-whisper) + FFmpeg para queimar a legenda |

## Instalar

```bash
npx skills add heygen-com/hyperframes     # escolha "Core Skills"; depois use /hyperframes
# Remotion, se precisar:  npx create-video@latest
pip install faster-whisper                # legenda; o modelo baixa de huggingface.co na 1ª vez
```

## Receitas rápidas (FFmpeg)

```bash
# 16:9 → 9:16 (Reels) com o vídeo centralizado e fundo desfocado
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920,boxblur=20[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:a copy out.mp4
# queimar legenda .srt
ffmpeg -i in.mp4 -vf "subtitles=legenda.srt:force_style='FontSize=14,Alignment=2,MarginV=60'" out.mp4
# cortar trecho sem reprocessar
ffmpeg -ss 00:00:10 -to 00:00:25 -i in.mp4 -c copy corte.mp4
```

## Passo a passo

1. Pergunte só o que faltar: formato (9:16 / 16:9 / 1:1), duração, texto/roteiro, marca (cores, fonte).
2. Roteiro primeiro (se for Reels, use a skill de roteiro/gancho do consultor de Instagram).
3. Gere, renderize e **assista**: extraia 1 frame a cada 2 s com FFmpeg e confira os frames antes de entregar.
4. Entregue o MP4 e o código-fonte para ajustes.

## Fora por enquanto
- *onetake* (grátis só para uso não comercial), *Collage B-roll* (depende do Gemini), *Lemo-Opuscar* e
  *Claude Animation Base*: anotados no catálogo; avaliamos se o agente de vídeo precisar.
