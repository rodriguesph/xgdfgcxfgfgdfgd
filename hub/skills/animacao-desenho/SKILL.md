---
name: animacao-desenho
description: Faz vídeos curtos de desenho animado com cara de pintado à mão (p5.js + p5.brush), com storyboard, personagem com emoções e render para MP4. Use para vinhetas, histórias animadas, abertura de episódio, mascote animado, ou "faz um desenho animado de…".
fonte: Reels @fabiojaniolima (instagram.com/reel/DfMyyGHPjG0) · github.com/JohnHeibel/ClaudeAnimationBase (MIT, 0ac8bf2) — não oficial da Anthropic; feito por John Heibel
---

# Animação estilo desenho

## Preparar (uma vez)
Precisa de Node.js, Google Chrome e ffmpeg.
```bash
git clone https://github.com/JohnHeibel/ClaudeAnimationBase.git animacao && cd animacao
git checkout 0ac8bf2
npm install
```

## Fazer um vídeo
1. Abra o Claude Code dentro da pasta e peça:
   > Leia ANIMATION_GUIDE.md e faça um vídeo de 15 segundos de <personagem> <ação>.
2. Ele faz o storyboard, constrói cena por cena, confere as próprias folhas de contato e gera `out/video.mp4`.
   Render manual: `node render.mjs --clip --out=out/video.mp4`.
3. **Troque o personagem:** o kit vem com o Clawd (mascote do Claude). Para o nosso uso, peça um
   personagem próprio ("troque o Clawd por <descrição>, com as mesmas 31 emoções").

## Dicas
- Sem placa de vídeo dedicada, o aquarela do p5.brush deixa o render lento (segundos por quadro):
  peça para trocar por preenchimento chapado.
- Mundo Potter: personagens e cenários nossos, sem copiar arte de obra protegida.
- Para legenda/corte/formato 9:16 depois, use `estudio-de-video`.
