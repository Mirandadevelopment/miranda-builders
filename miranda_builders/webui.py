HTML = r"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Miranda Builders</title><style>
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,Arial;background:#070b16;color:#eef2ff}
header{padding:28px 5vw;background:radial-gradient(circle at 80% 0,#5b3df533,transparent 35%),linear-gradient(120deg,#0b1226,#111a35);border-bottom:1px solid #26345e}
h1{font-size:clamp(30px,5vw,54px);margin:0}.sub{color:#aebadd}.gold{color:#f5c451}
main{padding:22px 5vw;display:grid;gap:18px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}
.card{background:#10182e;border:1px solid #26345e;border-radius:18px;padding:18px;box-shadow:0 14px 35px #0005}
.num{font-size:36px;font-weight:800}.muted{color:#aebadd}input,select,textarea,button{width:100%;padding:12px;border-radius:12px;border:1px solid #34477d;background:#0a1122;color:#fff;margin:6px 0}
button{background:linear-gradient(90deg,#6d4aff,#00a6ff);font-weight:800;cursor:pointer;border:0}button.ghost{background:#182445}
.bar{height:12px;background:#1c294d;border-radius:99px;overflow:hidden}.bar i{display:block;height:100%;background:linear-gradient(90deg,#f5c451,#00d084)}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}.task{background:#0a1122;border:1px solid #26345e;border-radius:14px;padding:12px;margin:10px 0}
.pill{display:inline-block;padding:3px 9px;border-radius:99px;background:#24335f;color:#cfe0ff;font-size:12px}
.project{cursor:pointer}.project.active{outline:2px solid #f5c451}.log{font-size:13px;border-bottom:1px solid #22315c;padding:8px 0}
@media(max-width:700px){main{padding:14px}}
</style></head><body>
<header><div class="pill">v__VERSION__ · local · sem chave de API</div>
<h1>Miranda <span class="gold">Builders</span></h1>
<p class="sub">Estúdio profissional de projetos com IA: ideia, PRD, agentes, sprints, revisão, testes e deploy. Por Allan Miranda, Mirandadeveloper.</p></header>
<main>
<section class="grid" id="stats"></section>
<section class="card"><h2>Progresso geral</h2><div class="bar"><i id="progress"></i></div><p class="muted" id="progressText"></p><div id="chart"></div></section>
<section class="grid">
<form class="card" id="newProject"><h2>Novo projeto</h2>
<input name="name" placeholder="Nome do projeto" required>
<textarea name="idea" placeholder="Qual dor ele resolve?" required></textarea>
<input name="audience" placeholder="Primeiro usuário">
<select name="template" id="templates"></select><button>Criar PRD + sprint</button></form>
<div class="card"><h2>Agentes</h2><div id="agents"></div></div>
</section>
<section><h2>Projetos</h2><div class="grid" id="projects"></div></section>
<section class="card" id="detail"></section>
<section><h2>Quadro de tarefas</h2><div class="cols" id="board"></div></section>
<section class="card"><h2>Logs</h2><div id="logs"></div></section>
</main><script>
let S=null,selected=null;const labels={backlog:'Backlog',doing:'Fazendo',review:'Revisão',done:'Pronto'};
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
async function api(path,opt){const r=await fetch(path,opt);const d=await r.json();if(!r.ok)throw Error(d.error||'Erro');return d}
async function load(){S=await api('/api/state');if(!selected&&S.projects[0])selected=S.projects[0].id;render()}
function render(){const m=S.metrics;
stats.innerHTML=[['Projetos',m.projects],['Tarefas',m.tasks],['Prontas',m.done],['Progresso',m.progress+'%']].map(x=>`<div class="card"><div class="num">${x[1]}</div><div class="muted">${x[0]}</div></div>`).join('');
progress.style.width=m.progress+'%';progressText.textContent=m.done+' de '+m.tasks+' tarefas concluídas';
chart.innerHTML=Object.entries(m.by_status).map(([k,v])=>`<p>${labels[k]} <b>${v}</b></p><div class="bar"><i style="width:${m.tasks?v*100/m.tasks:0}%"></i></div>`).join('');
templates.innerHTML=S.templates.map(t=>`<option value="${t.id}">${esc(t.name)} · ${esc(t.stack)}</option>`).join('');
agents.innerHTML=S.agents.map(a=>`<p><b>${a.icon} ${esc(a.name)}</b><br><span class="muted">${esc(a.role)}</span></p>`).join('');
projects.innerHTML=S.projects.map(p=>`<article class="card project ${p.id===selected?'active':''}" onclick="selected='${p.id}';render()"><span class="pill">${p.demo?'Exemplo':'Real'}</span><h3>${esc(p.name)}</h3><p class="muted">${esc(p.idea)}</p><small>${esc(p.stack)}</small></article>`).join('');
const p=S.projects.find(x=>x.id===selected);
detail.innerHTML=p?`<h2>${esc(p.name)}</h2><p><b>Problema:</b> ${esc(p.prd.problem)}</p><p><b>Público:</b> ${esc(p.prd.audience)}</p><p><b>Resultado:</b> ${esc(p.prd.outcome)}</p><p><b>Escopo:</b> ${p.prd.scope.map(esc).join(' · ')}</p><p><b>Riscos:</b> ${p.prd.risks.map(esc).join(' · ')}</p>
<button onclick="downloadPack()">Baixar pacote PRD + prompts</button>
<form id="addTask"><input name="title" placeholder="Nova tarefa" required><select name="agent">${S.agents.map(a=>`<option value="${a.id}">${esc(a.name)}</option>`).join('')}</select><button class="ghost">Adicionar tarefa</button></form>`:'<p>Nenhum projeto.</p>';
const form=document.getElementById('addTask');if(form)form.onsubmit=async e=>{e.preventDefault();const f=new FormData(form);await api('/api/tasks',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({project_id:selected,title:f.get('title'),agent:f.get('agent')})});load()};
board.innerHTML=Object.keys(labels).map(st=>`<div class="card"><h3>${labels[st]}</h3>${S.tasks.filter(t=>t.project_id===selected&&t.status===st).map(t=>`<div class="task"><span class="pill">${esc(t.agent)} · sprint ${t.sprint}</span><p>${esc(t.title)}</p><select onchange="moveTask('${t.id}',this.value)">${Object.keys(labels).map(x=>`<option ${x===st?'selected':''} value="${x}">${labels[x]}</option>`).join('')}</select></div>`).join('')||'<p class="muted">Vazio</p>'}</div>`).join('');
logs.innerHTML=S.logs.map(l=>`<div class="log"><span class="pill">${esc(l.kind)}</span> ${esc(l.message)}<br><small class="muted">${esc(l.at)}</small></div>`).join('');}
async function moveTask(id,status){await api('/api/tasks/status',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({task_id:id,status})});load()}
function downloadPack(){location.href='/api/export?project_id='+encodeURIComponent(selected)}
newProject.onsubmit=async e=>{e.preventDefault();const f=new FormData(e.target);const p=await api('/api/projects',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(Object.fromEntries(f))});selected=p.id;e.target.reset();load()};
load().catch(e=>alert(e.message));
</script></body></html>"""
