"""Original local studio core: projects, agent templates, sprints, logs, metrics.

No external AI call is made and no API key is stored. The studio prepares
context, PRDs, task plans and prompt packs that the owner can run in the AI
tool of their choice, then track review and deploy here.
"""
from __future__ import annotations

import json
import os
import re
import tempfile
import uuid
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

STATUSES = ("backlog", "doing", "review", "done")
AGENTS = [
    {"id": "architect", "name": "Arquiteto", "role": "Escopo, PRD, arquitetura e riscos", "icon": "◇"},
    {"id": "builder", "name": "Construtor", "role": "Implementa uma tarefa por vez com contexto fechado", "icon": "⬢"},
    {"id": "reviewer", "name": "Revisor", "role": "Revisa diff, segurança e regressões", "icon": "◎"},
    {"id": "tester", "name": "Testador", "role": "Testes, casos de borda e prova de uso real", "icon": "✓"},
    {"id": "deployer", "name": "Publicador", "role": "Release, changelog, deploy e monitoramento", "icon": "▲"},
]
TEMPLATES = [
    {"id": "saas", "name": "SaaS / painel", "stack": "Python, API, banco, frontend", "focus": "login, dados, cobrança e painel"},
    {"id": "automation", "name": "Automação / bot", "stack": "Python ou Node.js, filas, APIs", "focus": "gatilhos, logs, retries e alertas"},
    {"id": "store", "name": "Loja / vitrine", "stack": "Web responsiva, catálogo, checkout", "focus": "produto, carrinho, pedido e confiança"},
    {"id": "agent", "name": "Agente de IA", "stack": "LLM, ferramentas, memória, guardrails", "focus": "contexto, aprovação humana e auditoria"},
    {"id": "desktop", "name": "App local", "stack": "Python, interface local, instalador", "focus": "primeiro uso em um clique e dados reais"},
]
SPRINT = [
    ("architect", "Fechar problema, público e resultado mensurável"),
    ("architect", "Escrever PRD curto com escopo e fora de escopo"),
    ("architect", "Desenhar arquitetura, dados e riscos de segurança"),
    ("builder", "Criar esqueleto executável e primeira tela com dado real"),
    ("builder", "Implementar fluxo principal ponta a ponta"),
    ("builder", "Tratar erros, estados vazios e permissões"),
    ("tester", "Escrever e rodar testes do fluxo principal e bordas"),
    ("reviewer", "Revisar diff, segredos, dependências e regressões"),
    ("deployer", "Preparar changelog, versão e checklist de release"),
    ("deployer", "Publicar, monitorar e registrar aprendizado"),
]


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def clean(value, limit=240):
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    if len(text) > limit:
        raise ValueError(f"Campo maior que {limit} caracteres")
    return text


def build_prd(name, idea, audience, template):
    return {
        "problem": idea,
        "audience": audience or "Primeiro usuário definido pelo dono do projeto",
        "outcome": "Entregar o fluxo principal funcionando, testado e publicável, sem inventar dado nem promessa.",
        "scope": [template["focus"], "interface operável", "logs e histórico", "testes e release"],
        "out_of_scope": ["função sem usuário real", "publicar sem prova", "guardar segredo no código"],
        "risks": ["escopo crescer sem corte", "IA alterar fora da tarefa", "deploy sem teste no ambiente real"],
        "acceptance": ["primeiro uso em menos de um minuto", "fluxo principal provado", "erro mostra caminho de recuperação"],
    }


def prompt_pack(project):
    prd = project["prd"]
    lines = [f"# Pacote de contexto: {project['name']}", "", "## Problema", prd["problem"], "",
             "## Público", prd["audience"], "", "## Resultado", prd["outcome"], "", "## Escopo"]
    lines += [f"- {x}" for x in prd["scope"]]
    lines += ["", "## Fora de escopo"] + [f"- {x}" for x in prd["out_of_scope"]]
    lines += ["", "## Regras para o agente",
              "- Trabalhe em uma tarefa por vez e prove com teste ou tela real.",
              "- Não invente cliente, preço, dado ou integração.",
              "- Não exponha segredo; pare antes de publicar, gastar ou apagar.",
              "- Atualize changelog e versão quando houver mudança real.", "", "## Tarefas"]
    return "\n".join(lines)


class Store:
    def __init__(self, path=None):
        self.path = Path(path or Path.cwd() / ".miranda-builders" / "data.json")
        self.data = self._load()

    def _load(self):
        if self.path.exists():
            try:
                data = json.loads(self.path.read_text(encoding="utf-8"))
                if isinstance(data, dict) and "projects" in data:
                    return data
            except (OSError, json.JSONDecodeError):
                pass
        data = {"projects": [], "tasks": [], "logs": []}
        self.data = data
        self.create_project("Exemplo: painel de pedidos", "Organizar pedidos e status sem planilha bagunçada",
                            "Pequeno comércio", "saas", demo=True)
        return self.data

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=self.path.parent, suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(self.data, fh, ensure_ascii=False, indent=2)
        os.replace(tmp, self.path)

    def log(self, kind, message):
        self.data["logs"].insert(0, {"id": uuid.uuid4().hex[:10], "at": now(), "kind": kind, "message": message})
        self.data["logs"] = self.data["logs"][:200]

    def create_project(self, name, idea, audience="", template_id="saas", demo=False):
        name, idea, audience = clean(name, 90), clean(idea, 500), clean(audience, 160)
        if not name or not idea:
            raise ValueError("Nome e ideia são obrigatórios")
        template = next((t for t in TEMPLATES if t["id"] == template_id), TEMPLATES[0])
        project = {"id": uuid.uuid4().hex[:12], "name": name, "idea": idea, "audience": audience,
                   "template": template["id"], "stack": template["stack"], "demo": bool(demo),
                   "created_at": now(), "prd": build_prd(name, idea, audience, template)}
        self.data["projects"].insert(0, project)
        for i, (agent, title) in enumerate(SPRINT):
            self.data["tasks"].append({"id": uuid.uuid4().hex[:12], "project_id": project["id"],
                "agent": agent, "title": title, "status": "doing" if i == 0 else "backlog",
                "sprint": 1 if i < 5 else 2, "created_at": now()})
        self.log("project", f"Projeto criado: {name}")
        self.save()
        return project

    def add_task(self, project_id, title, agent="builder"):
        if not any(p["id"] == project_id for p in self.data["projects"]):
            raise ValueError("Projeto não encontrado")
        if agent not in {a["id"] for a in AGENTS}:
            raise ValueError("Agente inválido")
        task = {"id": uuid.uuid4().hex[:12], "project_id": project_id, "agent": agent,
                "title": clean(title, 180), "status": "backlog", "sprint": 1, "created_at": now()}
        if not task["title"]:
            raise ValueError("Tarefa vazia")
        self.data["tasks"].append(task)
        self.log("task", f"Tarefa criada: {task['title']}")
        self.save()
        return task

    def set_task_status(self, task_id, status):
        if status not in STATUSES:
            raise ValueError("Status inválido")
        for task in self.data["tasks"]:
            if task["id"] == task_id:
                task["status"] = status
                self.log("task", f"{task['title']} -> {status}")
                self.save()
                return task
        raise ValueError("Tarefa não encontrada")

    def delete_project(self, project_id):
        before = len(self.data["projects"])
        self.data["projects"] = [p for p in self.data["projects"] if p["id"] != project_id]
        self.data["tasks"] = [t for t in self.data["tasks"] if t["project_id"] != project_id]
        if len(self.data["projects"]) == before:
            raise ValueError("Projeto não encontrado")
        self.log("project", "Projeto removido")
        self.save()

    def metrics(self):
        tasks = self.data["tasks"]
        by_status = Counter(t["status"] for t in tasks)
        by_agent = Counter(t["agent"] for t in tasks)
        total = len(tasks)
        done = by_status.get("done", 0)
        return {"projects": len(self.data["projects"]), "tasks": total, "done": done,
                "progress": round(done * 100 / total) if total else 0,
                "by_status": {s: by_status.get(s, 0) for s in STATUSES},
                "by_agent": {a["id"]: by_agent.get(a["id"], 0) for a in AGENTS}}

    def state(self):
        return {"projects": self.data["projects"], "tasks": self.data["tasks"],
                "logs": self.data["logs"][:60], "agents": AGENTS, "templates": TEMPLATES,
                "metrics": self.metrics()}

    def export_markdown(self, project_id):
        project = next((p for p in self.data["projects"] if p["id"] == project_id), None)
        if not project:
            raise ValueError("Projeto não encontrado")
        tasks = [t for t in self.data["tasks"] if t["project_id"] == project_id]
        body = prompt_pack(project)
        body += "\n" + "\n".join(f"- [{ 'x' if t['status']=='done' else ' '}] ({t['agent']}/{t['status']}) {t['title']}" for t in tasks)
        body += "\n\nGerado pelo Miranda Builders, por Allan Miranda (Mirandadeveloper).\n"
        return body
