---
name: kit-programacao
description: Kit de engenharia para os nossos aplicativos (ex.: Praxis). Escolhe e instala a skill certa: Ponytail (escrever o mínimo de código), skills do Matt Pocock (diagnosticar bugs, TDD, revisão, arquitetura) e Security Audit da Cloudflare (auditoria de segurança). Use ao programar, corrigir bug, revisar mudança, antes de publicar uma versão, ou quando pedirem "auditoria de segurança".
fonte: Reels @fernandobiagioni.ia (instagram.com/reel/DgvjrHqRRgW) · github.com/DietrichGebert/ponytail (MIT, 1cd09b4) · github.com/mattpocock/skills (MIT, de544d8) · github.com/cloudflare/security-audit-skill (MIT, b76cf16)
---

# Kit de programação

## O que usar e quando

| Situação | Skill | Custo |
|---|---|---|
| Qualquer código novo | **Ponytail**: antes de escrever, sobe a "escada": isso precisa existir? já existe no projeto? a biblioteca padrão faz? o navegador/plataforma faz? só então o mínimo, com um teste pequeno | economiza (~45% menos código, ~25% menos custo segundo o autor) |
| Bug difícil / "tá quebrado" / lento | Pocock `diagnosing-bugs` | normal |
| Feature nova com regra de negócio | Pocock `tdd` (teste primeiro) | normal |
| Antes de juntar uma mudança | Pocock `code-review` ou `/ponytail-review` | normal |
| Código virou bagunça | Pocock `improve-codebase-architecture` + `mapa-do-projeto` | normal |
| Ideia ainda vaga | Pocock `grill-me` (o Claude te entrevista até o plano ficar claro) | baixo |
| Antes de lançar / dados sensíveis (login, alunos, pagamentos) | **Cloudflare security-audit** | **alto: 20 min a 2,5 h e US$ 17–51 por auditoria completa.** Sempre avise o custo e peça OK antes. |

## Instalar (no Claude Code, na pasta do projeto)

```text
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
claude plugin install mattpocock-skills@claude-plugins-official
```

Security audit (cópia, não link simbólico; o autor recomenda assim):
```bash
git clone https://github.com/cloudflare/security-audit-skill.git ~/src/security-audit-skill
cp -rL ~/src/security-audit-skill/skills/security-audit .claude/skills/
```
Precisa de Node 18+ e git. Ele pergunta antes de criar subagentes e antes de consultar bancos de vulnerabilidades.

## Regras
- Ponytail fica sempre ligado; os outros, sob demanda.
- Os achados de segurança são pistas, não prova: confirme antes de mudar o código.
- Nada é publicado ou enviado sem o usuário pedir.
