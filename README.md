# Miranda Builders v0.1.0

Professional local studio for building software with AI, by **Allan Miranda (Mirandadeveloper)**, Magé, RJ.

Turn an idea into a short PRD, a two-sprint task plan, role-based agent prompts, review/test/deploy checklists, activity logs and progress charts. It runs locally, stores data on your machine, makes no external AI call and stores no API key.

## Windows: start here

Download ZIP, extract it, open the inner folder and double-click `INICIAR.bat`. It finds Python 3.10+, installs official Python 3.12 when missing, and opens `http://127.0.0.1:8772/`. Internet and a Windows permission prompt may be required during Python installation. If Windows blocks the downloaded launcher, right-click it, open Properties, mark Unblock when available, then run it. Never disable Smart App Control just to run this.

## What it does

- 5 project templates: SaaS, automation/bot, store, AI agent and local app
- Automatic PRD: problem, audience, outcome, scope, out of scope, risks and acceptance
- 5 agent roles: architect, builder, reviewer, tester and publisher
- 10-task plan across two sprints, kanban status and custom tasks
- Progress metrics and charts by status and agent
- Activity logs and local JSON persistence
- Markdown export with context and prompt rules for your chosen AI tool
- Clearly labeled example project on first run

## CLI

```bash
python -m miranda_builders serve --port 8772
python -m miranda_builders create "My project" "Pain it solves" --template agent
python -m miranda_builders status
python -m miranda_builders --version
```

## Honest limits

This studio organizes and tracks the build. It does not secretly call an AI model, write your whole product alone, publish, spend money or guarantee sales. You review each task, run the chosen AI tool with the exported context, prove the result and approve release.

## Português

Estúdio local profissional para construir sistemas com IA: ideia, PRD, agentes por função, sprints, tarefas, logs, gráficos, revisão, testes e deploy. Sem chamada externa de IA e sem guardar chave. Autor: Allan Miranda, Mirandadeveloper.

## Development

```bash
python -m unittest discover -s tests -v
```

MIT License. Original implementation inspired by the public concept of AI-assisted development workflows; no paid course material or third-party code copied.
