---
name: anatomia-interativa
description: Explica uma ideia construindo um objeto interativo de verdade: peças isométricas/3D que a pessoa gira, desmonta e explora (motor, relógio, órgão do corpo, objeto mágico, processo). Use para "mostra como funciona X", explicação visual de conceito complexo, peça de aula ou e-book, ou uma página "explorável" para o Mundo Potter.
fonte: Reels @natmoraesd (instagram.com/reel/DgtIrINxefC) · github.com/wheresryan22/anatomy (MIT, 1482e84) · github.com/joonsp/threejs-skills (MIT, 82b8138) — não oficial, achado por busca
---

# Anatomia interativa

## Qual usar

| Pedido | Ferramenta |
|---|---|
| Objeto/conceito em peças, isométrico, leve, roda no navegador sem build | **Anatomy** (wheresryan22). Zero dependências, Node 20.10+. |
| Órgão do corpo "vivo" com fisiologia (coração batendo, olho) | threejs-skills `living-anatomy` |
| Máquina/mecanismo com simulação física e corte em raio-x | threejs-skills `science-visualiser` |
| Mundo em miniatura que "vive" (vila, escola, castelo) | threejs-skills `living-diorama` (bom para cenários do Mundo Potter) |

## Instalar

```bash
npx skills add wheresryan22/anatomy -g -a claude-code      # vai para ~/.claude/skills/anatomy
```
```text
/plugin marketplace add joonsp/threejs-skills
/plugin install threejs-skills@threejs-skills
```

## Usar
1. Peça direto: "/anatomy motor a combustão de 4 tempos, mostrando o pistão descendo".
2. Ele gera uma página HTML onde dá para girar e desmontar. Confira no navegador (print com Playwright).
3. Para virar aula, encaixe a figura numa `aula-interativa`.

## Atenção
- **Nunca rode `scripts/publish.mjs --submit` do Anatomy:** ele envia o seu modelo para a galeria
  pública do autor no GitHub.
- Os do threejs-skills usam vários agentes em paralelo e Vite: são mais pesados (minutos, mais custo).
- Para o Mundo Potter: use universo e nomes próprios nossos, sem copiar arte/personagens de obra protegida.
