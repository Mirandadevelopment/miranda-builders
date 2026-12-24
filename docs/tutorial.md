# Tutorial completo — Miranda Builders

Por **Allan Miranda (Mirandadeveloper)**, Magé, RJ, Brasil. Versão **0.1.1**.

## O que é

O Miranda Builders é um estúdio local e profissional para construir software
com ajuda de IA sem perder o controle do projeto. Você entra com uma ideia e
ele organiza:

- um **PRD** curto (documento do produto): problema, público, resultado
  esperado, escopo, fora de escopo, riscos e critérios de aceitação;
- um plano de **10 tarefas em 2 sprints**, em quadro kanban;
- **5 agentes por função** (arquiteto, construtor, revisor, testador e
  publicador), cada um com seu papel e suas regras de prompt;
- checklists de revisão, testes e publicação;
- registros de atividade (logs), métricas e gráficos de progresso;
- exportação em Markdown com o pacote de contexto para colar na ferramenta
  de IA que você escolher.

Tudo roda no seu computador, em `127.0.0.1`, sem chamada externa de IA e
sem guardar chave de API. Os dados ficam em arquivo local seu.

## Para quem serve

- Quem tem uma ideia de sistema, loja, bot ou automação e quer sair do papel
  com ordem, em vez de pedir código solto para a IA.
- Quem já usa IA para programar e quer revisar, testar e publicar com
  método, registrando o que foi feito.
- Quem atende cliente e precisa mostrar plano, progresso e próximos passos.

## Instalação no Windows, passo a passo

1. Baixe o ZIP do projeto (botão **Code → Download ZIP** no GitHub ou o
   arquivo da release).
2. Clique com o botão direito no ZIP e escolha **Extrair tudo**. Não rode
   de dentro do ZIP.
3. Abra a pasta extraída. Se houver uma pasta dentro de outra com o mesmo
   nome, entre na pasta de dentro, onde está o arquivo `INICIAR.bat`.
4. Dê dois cliques em **`INICIAR.bat`**.
   - Se o PC já tiver Python 3.10 ou mais novo, ele abre direto.
   - Se não tiver, o iniciador instala o Python 3.12 oficial (primeiro pelo
     `winget`, depois pelo instalador do python.org). Isso precisa de
     internet e o Windows pode pedir sua confirmação (UAC): clique em **Sim**
     só se a janela for do instalador oficial do Python.
5. O navegador abre em `http://127.0.0.1:8772/`. Esse endereço é o seu
   próprio computador, não é um site da internet.
6. Na primeira abertura existe um projeto de exemplo, identificado como
   exemplo, para você ver a tela funcionando. Pode apagar quando quiser.
7. Para fechar, feche a janela preta do iniciador (ou aperte `Ctrl+C` nela).
   Para usar de novo, dois cliques no `INICIAR.bat`.

### Se o Windows bloquear o INICIAR.bat

Downloads da internet podem vir marcados e o Controle de Aplicativo
Inteligente pode bloquear o arquivo. Faça assim:

1. Clique com o botão direito em `INICIAR.bat` → **Propriedades**.
2. Se aparecer a opção **Desbloquear**, marque, clique em **Aplicar** e
   depois em **OK**.
3. Dê dois cliques de novo.

Nunca desligue o Controle de Aplicativo Inteligente nem o antivírus só para
rodar este programa. Se não houver a opção Desbloquear, abra o Prompt de
Comando dentro da pasta e rode `INICIAR.bat` por lá, ou use o modo manual
abaixo.

### Instalação manual (qualquer sistema)

Requer Python 3.10 ou mais novo. Sem bibliotecas externas.

```sh
python -m miranda_builders serve --port 8772
```

Depois abra `http://127.0.0.1:8772/` no navegador. No Windows, se `python`
abrir a Microsoft Store, use `py -3 -m miranda_builders serve`. Nunca use
`python3` no Windows: ele costuma cair no atalho da loja.

## Como usar, do zero ao projeto publicado

### 1. Crie o projeto

Escolha um dos 5 modelos, conforme o tipo de sistema:

- **SaaS/painel**: sistema com login, telas e dados de clientes.
- **Automação/bot**: robô que executa tarefa repetida.
- **Loja**: vitrine, catálogo e pedidos.
- **Agente de IA**: assistente com função definida e limites claros.
- **App local**: programa que roda no computador do usuário.

Informe nome, a ideia em uma frase e quem vai usar (público). Exemplo:
nome "Agenda da Barbearia", ideia "cliente marca horário pelo celular sem
ligar", público "barbearias de bairro".

### 2. Leia e ajuste o PRD

O sistema monta o PRD a partir da ideia: problema, público, resultado,
escopo (o que entra), fora de escopo (o que **não** entra agora), riscos e
critérios de aceitação (como saber que ficou pronto). Leia com calma: é
esse documento que impede a IA de inventar função que você não pediu.
Ajuste o que estiver errado antes de construir.

### 3. Siga as tarefas das sprints

O plano vem com 10 tarefas em 2 sprints, já distribuídas entre os agentes:

- **Arquiteto**: desenha a estrutura antes do código.
- **Construtor**: implementa uma tarefa por vez.
- **Revisor**: confere o que foi feito, procurando erro e exagero.
- **Testador**: prova que funciona, com teste de verdade.
- **Publicador**: prepara versão, changelog e lançamento.

Mova cada tarefa no kanban conforme anda (a fazer, fazendo, feito) e crie
tarefas próprias quando aparecer algo novo. Os gráficos mostram progresso
por status e por agente, e os logs registram o que aconteceu.

### 4. Exporte o contexto para a sua IA

Na exportação em Markdown vai o pacote completo: PRD, tarefa atual, papel do
agente e regras de prompt (não inventar dado, provar com teste, não publicar
sem aprovação). Cole esse texto na ferramenta de IA que você usa, peça a
tarefa da vez, revise o resultado e só então marque como feita.

Regra de ouro: **uma tarefa por vez, com prova**. Se a IA disser "pronto"
sem mostrar teste ou tela funcionando, não está pronto.

### 5. Revise, teste e publique

Antes de publicar, passe pelos checklists de revisão e testes. Para lançar,
registre a versão e o que mudou (changelog), como este próprio projeto faz.
Publicação, gasto e promessa para cliente continuam sendo decisão sua: o
estúdio organiza, quem aprova é você.

## Linha de comando

```sh
python -m miranda_builders serve --port 8772
python -m miranda_builders create "Agenda da Barbearia" "Cliente marca horario pelo celular" --template saas --audience "barbearias de bairro"
python -m miranda_builders status
python -m miranda_builders --version
```

Os modelos aceitos no `--template` são: `saas` (SaaS/painel), `automation`
(automação/bot), `store` (loja), `agent` (agente de IA) e `desktop` (app
local). Confira o modelo no projeto criado: um nome fora dessa lista cai no
modelo padrão `saas`.

## Onde ficam os dados

- Projetos, tarefas e logs ficam em `.miranda-builders/data.json`, dentro da
  pasta de onde você roda o programa, no seu computador.
- Nada é enviado para servidor nenhum. Sem conta, sem cadastro, sem chave
  de API guardada.
- Para fazer backup, copie esse arquivo. Para começar do zero, feche o
  programa e apague a pasta `.miranda-builders` (você perde os projetos).

## Limites honestos

- O estúdio **organiza e acompanha** a construção. Ele não chama modelo de
  IA sozinho, não escreve seu produto inteiro sem você e não publica nada
  por conta própria.
- Ele não gasta seu dinheiro, não promete venda nem garante que a ideia vai
  dar certo. Quem valida com cliente real é você.
- A qualidade do resultado depende do PRD e da sua revisão. PRD fraco gera
  sistema fraco, com ou sem IA.
- Não foi feito para guardar senha, token ou dado sensível de cliente. Não
  cole segredo no projeto nem na exportação.

## Perguntas frequentes

**Precisa de internet?**
Só na primeira instalação, se faltar o Python, e para usar a sua ferramenta
de IA. O estúdio em si roda offline.

**Ele usa qual IA?**
Nenhuma por dentro. Ele prepara o contexto em Markdown para a ferramenta
que você já usa, sem guardar sua chave.

**Posso usar para projeto de cliente?**
Pode. O PRD, as sprints e os logs ajudam a mostrar plano e progresso. Só
não cole dado sensível do cliente no projeto.

**Apaguei uma tarefa sem querer. E agora?**
Crie a tarefa de novo pelo quadro. Se tiver backup do `data.json`, feche o
programa, restaure o arquivo e abra de novo.

**Como atualizo?**
Baixe a versão nova, extraia em outra pasta e rode o `INICIAR.bat`. A
versão aparece na tela e no comando `python -m miranda_builders --version`.
O histórico de mudanças está no `CHANGELOG.md`. Seus dados ficam no
`data.json` da pasta antiga: copie para a nova se quiser manter os projetos.

**Deu erro ao abrir. E agora?**
Confira se extraiu o ZIP por completo, se está na pasta certa (a que tem o
`INICIAR.bat`) e se nenhum outro programa está usando a porta 8772. No
Windows, tente `py -3 -m miranda_builders serve` no Prompt de Comando
dentro da pasta e leia a mensagem de erro com calma.

## Desenvolvimento

```sh
python -m unittest discover -s tests -v
```

Licença MIT. Implementação original, inspirada no conceito público de
fluxos de desenvolvimento assistidos por IA, sem copiar código nem material
de curso pago. Autor: Allan Miranda (Mirandadeveloper), Magé, RJ, Brasil.
