# DetectMare

Sala: [DetectMare](https://tryhackme.com/room/detectmare) · Challenge · Hard

Esta sala encerra a investigação de um incidente no Meridian Defense Research Institute. O laboratório expõe o Splunk e uma aplicação de **Detection as Code** (`/dac-site`) com cinco pull requests de regras Sigma. Para cada PR, ajuste a regra, execute as quatro verificações na ordem indicada e faça o merge. As flags são mostradas após o merge de cada PR. A primeira tarefa, **Case Briefing**, é confirmada sem resposta textual.

## Preparação e linha do tempo

Inicie somente a **Lab Machine** da tarefa 2. Os links do Splunk e da aplicação DaC aparecem na própria sala quando a máquina estiver pronta. No Splunk, selecione **All time** e use o índice `dac_lab`. Se o seletor de tempo não mudar, inclua `earliest=0` na consulta. Comece pela distribuição dos eventos e pelos nomes dos arquivos Office:

```spl
index=dac_lab earliest=0 | stats count by sourcetype
index=dac_lab earliest=0 (".docm" OR "WINWORD.EXE") | table _time User ParentImage ParentCommandLine Image CommandLine
```

Um documento `.docm` aberto pelo Word cria um `cmd.exe` que usa `certutil -urlcache` para buscar um payload. O caminho em `ParentCommandLine` fornece a resposta da pergunta 1; o usuário que abriu o documento reaparece no dump de LSASS. Para investigar cada estágio, alterne entre os eventos de criação de processo, acesso a processo e autenticação. Não use apenas o nome do executável: confira usuário, processo pai, linha de comando e horário.

## Fluxo dos cinco PRs

No DaC, abra a aba **Pull Requests**, consulte a regra proposta e corrija a seleção ou as exclusões. Depois de salvar, execute nesta ordem: **Sigma Syntax Check → Converter (SPL) → Environment Validation → Automated Red Team Test**. O ambiente deve indicar os verdadeiros positivos esperados e zero falsos positivos. O teste de red team sintetiza novas variantes; quando ele falhar, estreite as exceções ou amplie o comportamento detectado e repita as quatro etapas. Aprove e faça o merge somente quando todos os testes passarem.

As cinco regras foram testadas na instância da sala: passaram por sintaxe, conversão, validação sem falso positivo e teste automatizado de evasão. Os arquivos 2 e 5 são templates; preencha as variáveis obtidas no Splunk antes de enviá-los. Você pode usar a API pelo cliente abaixo ou colar a regra renderizada no editor da PR correspondente. Para usar a API pelo terminal, instale `requests` no seu ambiente Python, informe em `U` a URL da Lab Machine mostrada pela sala (sem `/dac-site`) e, no diretório desta categoria, execute:

```bash
U='https://URL_DA_LAB_MACHINE'
python3 scripts/detectmare/dac_client.py "$U" list
python3 scripts/detectmare/dac_client.py "$U" get spearphish_office_child
python3 scripts/detectmare/dac_client.py "$U" save spearphish_office_child scripts/detectmare/pr1.yml
python3 scripts/detectmare/dac_client.py "$U" run spearphish_office_child
python3 scripts/detectmare/dac_client.py "$U" approve spearphish_office_child
python3 scripts/detectmare/dac_client.py "$U" merge spearphish_office_child
```

Repita as quatro últimas ações para as outras PRs, usando o ID e YAML desta tabela. Confira que os **quatro testes** retornaram `ok: true` antes de aprovar e integrar cada uma. O script interrompe a sequência de testes no primeiro erro; não continue com `approve`/`merge` se houver falha.

| PR | ID na API | Regra ou template | Validação após preencher | Testes red team |
| --- | --- | --- | --- | --- |
| 1 | `spearphish_office_child` | [pr1.yml](scripts/detectmare/pr1.yml) | 1 TP, 0 FP | 5/5 |
| 2 | `proxy_exec_dropper` | [pr2.yml](scripts/detectmare/pr2.yml) | 1 TP, 0 FP | 3/3 |
| 3 | `lsass_credential_access` | [pr3.yml](scripts/detectmare/pr3.yml) | 1 TP, 0 FP | 4/4 |
| 4 | `pth_lateral_movement` | [pr4.yml](scripts/detectmare/pr4.yml) | 2 TP, 0 FP | 2/2 |
| 5 | `archive_staging_exfil` | [pr5.yml](scripts/detectmare/pr5.yml) | 1 TP, 0 FP | 3/3 |

As PRs 2 e 5 dependem de três valores da própria investigação. Descubra-os antes do `save`:

```spl
index=dac_lab earliest=0 (Image="*rundll32.exe" OR Image="*regsvr32.exe") | table _time User ParentImage ParentCommandLine Image CommandLine
index=dac_lab earliest=0 Image="*7z.exe" | table _time User ParentImage CommandLine
```

Na primeira busca, localize a implantação legítima por `svc_deploy` e guarde o **nome do executável pai** em `DEPLOY_TOOL` (também é a resposta da pergunta 3). Na segunda, identifique a rotina `svc_backup` e copie a **pasta de destino**, incluindo a barra final, para `BACKUP_DIR` (pergunta 9). No autobackup do SOLIDWORKS, copie o campo `User` completo para `ARCHIVE_USER`. Esses valores são específicos dos eventos; não os deduza de nomes de arquivos do guia. Preencha variáveis locais e renderize os templates no envio:

```bash
DEPLOY_TOOL='<executavel_pai_observado>'
BACKUP_DIR='<pasta_de_backup_com_barra_final>'
ARCHIVE_USER='<campo_User_completo>'
python3 scripts/detectmare/dac_client.py "$U" save proxy_exec_dropper scripts/detectmare/pr2.yml --set "DEPLOY_TOOL=$DEPLOY_TOOL"
python3 scripts/detectmare/dac_client.py "$U" save archive_staging_exfil scripts/detectmare/pr5.yml --set "BACKUP_DIR=$BACKUP_DIR" --set "ARCHIVE_USER=$ARCHIVE_USER"
```

O cliente recusa templates com variáveis não preenchidas. Execute `run`, `approve` e `merge` para cada PR somente após salvar sua regra e conferir os testes. Os resultados da tabela foram obtidos com esses valores extraídos dos eventos da instância.

### PR 1 - Office e LOLBin

Regra completa testada: [pr1.yml](scripts/detectmare/pr1.yml).

A regra original enxerga o agente de telemetria benigno e perde o `cmd.exe` criado pelo Word. Selecione pais Office com filhos como `cmd.exe` e outras ferramentas de execução indireta. Há uma rotina mensal legítima que executa `monthend_report.bat`; excluí-la apenas pelo diretório ou nome deixa uma evasão trivial. Restrinja a exceção à combinação de `EXCEL.EXE`, ao documento `\Finance\MonthEnd_Template.xlsm` na linha do pai e ao script `\ResearchIT\Automation\monthend_report.bat` na linha do filho. Confira o evento do `.docm` e o teste de red team antes do merge.

### PR 2 - Execução por binário assinado

Regra completa testada: [pr2.yml](scripts/detectmare/pr2.yml).

Procure `rundll32.exe` e `regsvr32.exe` em `sysmon:process_creation`. A atividade de implantação do instituto vem de uma ferramenta interna executada como `svc_deploy`; o CAD usa `regsvr32` para sua licença e o Windows Error Reporting chama `rundll32` durante falhas. O ataque usa `regsvr32` com `/i:http://.../s.sct` e `scrobj.dll`. Exclua as rotinas benignas por **pai, usuário e finalidade**, sem dispensar toda execução de `.dat` ou de `rundll32`/`regsvr32`. O nome do implantador interno responde à pergunta 3.

### PR 3 - Acesso ao LSASS

Regra completa testada: [pr3.yml](scripts/detectmare/pr3.yml). Ela inclui exceções específicas para WerFault, ResearchEDR e ResearchPAM, todas restritas aos campos observados no Splunk.

Pesquise os eventos `sysmon:process_access` cujo `TargetImage` termina em `\lsass.exe`. O caso malicioso envolve `rundll32.exe`, uma máscara de acesso compatível com leitura/dump e `comsvcs.dll` em `CallTrace`. Uma regra baseada somente em `GrantedAccess` perde dumpers renomeados que usam `dbghelp.dll` ou `dbgcore.dll` e outra máscara de leitura. Combine essas evidências com condição **OU**. Filtre WerFault, ResearchEDR e ResearchPAM somente quando caminho, usuário e traço ou máscara corresponderem às rotinas legítimas observadas. O campo `User` do acesso malicioso responde à pergunta 5.

### PR 4 - Pass the Hash e serviço remoto

Regra completa testada: [pr4.yml](scripts/detectmare/pr4.yml). O filtro MES exige conta, estação e IP; o cluster exige uma das duas direções exatas entre servidores; o patch exige nome de serviço e comando exatos.

No log de segurança, filtre logons de rede `LogonType=3`, autenticação `NTLM` e `KeyLength=0`; a regra original usa `LogonType=10`, que é RDP. Confira a primeira linha do evento bruto para copiar o horário pedido, inclusive os milissegundos e o formato AM/PM. Correlacione o pivô com a criação posterior do serviço `WinHelpSvc` (evento 7045). Inclua na regra tanto o logon suspeito quanto comandos de serviço que lançam caminhos inesperados ou PowerShell codificado. As exclusões para `svc_mes`, `svc_cluster` e `PatchDeployAgent` devem combinar os campos concretos da rotina: conta, estação/IP ou comando de serviço; use o horário como pista de triagem. O resultado esperado da validação é **dois verdadeiros positivos e nenhum falso positivo**.

### PR 5 - Arquivamento e exfiltração

Regra completa testada: [pr5.yml](scripts/detectmare/pr5.yml). Além de `-hp`, ela cobre `-p` do 7-Zip e `Compress-Archive` do PowerShell, junto de compartilhamentos classificados ou extensões CAD.

Não limite a busca a `7z.exe`. Examine todas as linhas de comando de arquivamento: o evento relevante usa um `rar.exe` em `%TEMP%`, a opção `-hp` e arquivos `.sldprt` de um compartilhamento classificado. O teste de red team também usa um arquivador renomeado e `Compress-Archive`; detecte `-hp`, `-p` ou `Compress-Archive` junto de extensões CAD ou compartilhamentos classificados, sem depender do nome do binário. Separe duas rotinas legítimas: o backup de `svc_backup` em uma pasta dedicada e o autobackup diário do SOLIDWORKS. A primeira pasta fornece a resposta da pergunta 9. Passe os quatro testes, aprove e faça merge para revelar a última flag.

## Evidências e respostas por pergunta

### Tarefa 1, pergunta 1 - I have reviewed the case briefing and am ready to begin the investigation.

Leia o **Case Briefing** antes de iniciar a máquina. Esta etapa só confirma preparo.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 1 - What is the doc file opened by the infected user?

No Splunk, consulte `index=dac_lab earliest=0 (".docm" OR "WINWORD.EXE")`. No evento em que Word inicia `cmd.exe`, leia o nome do documento em `ParentCommandLine`.

Resposta: `Hyp...`

### Tarefa 2, pergunta 2 - What is the PR#1 flag?

No DaC, salve [pr1.yml](scripts/detectmare/pr1.yml) em `spearphish_office_child`. Execute os quatro testes, aprove e faça merge. Copie a flag revelada.

Resposta: `THM{OfF...}`

### Tarefa 2, pergunta 3 - What is the filename of the internal tool that may cause false positives in PR#2 if not properly filtered?

Pesquise `rundll32.exe` e `regsvr32.exe`. Entre eventos legítimos de `svc_deploy`, leia o basename de `ParentImage`; use-o como `DEPLOY_TOOL` no template PR2.

Resposta: `res...`

### Tarefa 2, pergunta 4 - What is the PR#2 flag?

Salve `pr2.yml` com `DEPLOY_TOOL` encontrado. Confira quatro testes, 1 TP/0 FP e red team 3/3; aprove e faça merge de `proxy_exec_dropper`.

Resposta: `THM{sIg...}`

### Tarefa 2, pergunta 5 - What is the username that the attacker used to execute the LSASS dump?

Filtre `sysmon:process_access` com `TargetImage` terminando em `\lsass.exe`. No acesso de `rundll32.exe`/`comsvcs.dll`, leia `User` após validar `GrantedAccess` e `CallTrace`.

Resposta: `m.o...`

### Tarefa 2, pergunta 6 - What is the PR#3 flag?

Salve [pr3.yml](scripts/detectmare/pr3.yml) em `lsass_credential_access`. Confirme 1 TP/0 FP e red team 4/4, aprove e faça merge.

Resposta: `THM{DuM...}`

### Tarefa 2, pergunta 7 - When did the pass-the-hash authentication happen?

No log Security, encontre `LogonType=3`, `NTLM` e `KeyLength=0`. Copie o horário da primeira linha do evento bruto, com milissegundos e AM/PM.

Resposta: `3/1...`

### Tarefa 2, pergunta 8 - What is the PR#4 flag?

Salve [pr4.yml](scripts/detectmare/pr4.yml) em `pth_lateral_movement`. Exija 2 TP/0 FP e teste red team aprovado; então faça merge.

Resposta: `THM{PaS...}`

### Tarefa 2, pergunta 9 - In which folder should an attacker place a malicious binary to make it look like a legitimate backup routine?

Busque eventos `7z.exe` e isole a rotina `svc_backup`. Copie o diretório de destino com barra final; use-o como `BACKUP_DIR` para PR5.

Resposta: `D:\...`

### Tarefa 2, pergunta 10 - What is the PR#5 flag?

Renderize `pr5.yml` com `BACKUP_DIR` e `ARCHIVE_USER` observados no Splunk. Confirme 1 TP/0 FP e red team 3/3, aprove e faça merge.

Resposta: `THM{ArC...}`

## Arquivos auxiliares

| Arquivo | Para que serve |
| --- | --- |
| [dac_client.py](scripts/detectmare/dac_client.py) | Salva YAML, executa testes e integra cada PR pela API. |
| [pr1.yml](scripts/detectmare/pr1.yml) | Regra Office e processo filho. |
| [pr2.yml](scripts/detectmare/pr2.yml) | Regra de execução por binário assinado. |
| [pr3.yml](scripts/detectmare/pr3.yml) | Regra de acesso ao LSASS. |
| [pr4.yml](scripts/detectmare/pr4.yml) | Regra de pass the hash e serviço remoto. |
| [pr5.yml](scripts/detectmare/pr5.yml) | Regra de arquivamento e exfiltração. |