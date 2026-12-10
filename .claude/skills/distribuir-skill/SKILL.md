---
name: distribuir-skill
description: Entrega uma skill do hub para um agente ou sessão de destino (vídeo, mundo Potter, consultor de Instagram, ou outro em hub/agentes/). Use depois de receber-skill, ou quando o usuário pedir "manda essa skill pro agente X", "o que o agente X tem instalado?", ou cadastrar um agente novo.
---

# Distribuir skill

## Escolher o destino

1. Se o usuário nomeou o destino, use-o.
2. Senão, compare a skill com o campo **Interesses** de cada perfil em `hub/agentes/*.md` e
   escolha o(s) melhor(es). Uma skill pode ir para vários agentes.
3. Destino que não existe ainda → crie o perfil a partir de `hub/agentes/_modelo.md` e
   pergunte ao usuário só o que faltar (onde o agente roda).

## Entregar, conforme o campo "Onde roda" do perfil

| Onde roda | Como entregar |
|---|---|
| **Repositório GitHub** (Claude Code) | `add_repo` com acesso push → copiar a pasta para `.claude/skills/<nome>/` do repo → commit num branch → **só abrir PR se o usuário pedir**. |
| **Sessão Claude Code ativa** | `send_message` para a sessão com o conteúdo do SKILL.md e a instrução: "salve em `.claude/skills/<nome>/SKILL.md` deste projeto". Descubra a sessão com `list_sessions` pelo título. |
| **Projeto no claude.ai / app** | Gerar `hub/pacotes/<nome>.zip` (a pasta da skill) e dizer ao usuário: Configurações → Capabilities/Skills → Upload. Ou colar nas instruções do projeto se for só prompt. |
| **Outro (GPT, n8n, etc.)** | Converter para o formato dele (prompt de sistema) em `hub/pacotes/<nome>-<destino>.md`. |

Para gerar o zip:
```bash
cd hub/skills && zip -r ../pacotes/<nome>.zip <nome>
```

## Registrar

- Em `hub/agentes/<agente>.md`, seção **Skills instaladas**: linha com nome, data e status.
- Em `hub/catalogo.md`, coluna **Destinos**.
- Status possíveis: `instalada` (entreguei e confirmei) · `pacote pronto` (usuário precisa
  subir) · `enviada` (mensagem mandada para sessão, falta confirmar).

Nunca diga que instalou se só gerou o pacote.
