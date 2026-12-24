# Miranda Builders v0.1.1

Professional local studio for building software with AI, by **Allan Miranda (Mirandadeveloper)**, Magé, RJ.

Turn an idea into a short PRD, a two-sprint task plan, role-based agent prompts, review/test/deploy checklists, activity logs and progress charts. It runs locally, stores data on your machine, makes no external AI call and stores no API key.

## Who it is for

Anyone with an idea for a system, store, bot or automation who wants order
instead of loose code requests to an AI; anyone already building with AI who
wants review, tests and release discipline with a record of what was done;
and anyone serving clients who needs to show plan, progress and next steps.

**Full step-by-step tutorial in Portuguese: [docs/tutorial.md](docs/tutorial.md)**
(installation, daily workflow, worked example, limits and FAQ).

## How it works

1. Create the project: pick one of the 5 templates, name it, state the idea
   in one sentence and who will use it.
2. Read and adjust the generated PRD before building. It is what stops the
   AI from inventing features you never asked for.
3. Work the two sprints task by task on the kanban board, one task at a
   time, each with proof (test or working screen) before marking it done.
4. Export the Markdown context pack and paste it into your chosen AI tool
   for the current task and agent role.
5. Review, test and only then publish, recording version and changes in a
   changelog. Publishing, spending and promises to clients stay your call.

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

## FAQ

**Does it need internet?** Only for the first install if Python is missing,
and for your own AI tool. The studio itself runs offline.

**Which AI does it use?** None inside. It prepares a Markdown context pack
for the tool you already use, and stores no API key.

**Where is my data?** In `.miranda-builders/data.json` next to where you run
it, on your machine. Copy that file to back up; delete the folder to start
over.

**How do I update?** Download the new version, extract it to a new folder
and run `INICIAR.bat`. Copy your `data.json` over to keep your projects.
Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## Honest limits

This studio organizes and tracks the build. It does not secretly call an AI model, write your whole product alone, publish, spend money or guarantee sales. You review each task, run the chosen AI tool with the exported context, prove the result and approve release.

## Português

Estúdio local profissional para construir sistemas com IA: ideia, PRD, agentes por função, sprints, tarefas, logs, gráficos, revisão, testes e deploy. Sem chamada externa de IA e sem guardar chave. Autor: Allan Miranda, Mirandadeveloper. Tutorial completo passo a passo: [docs/tutorial.md](docs/tutorial.md).

## Development

```bash
python -m unittest discover -s tests -v
```

MIT License. Original implementation inspired by the public concept of AI-assisted development workflows; no paid course material or third-party code copied.
