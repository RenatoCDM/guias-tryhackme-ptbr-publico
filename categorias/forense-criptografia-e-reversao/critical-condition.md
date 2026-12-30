# Critical Condition

Guia da sala [Critical Condition](https://tryhackme.com/room/criticalcondition), um Challenge Medium de engenharia de detecções. A investigação combina um relatório de incidente, eventos no Splunk e cinco pull requests de regras Sigma em uma aplicação **Detection as Code** (DaC). Cada regra precisa passar por verificação de sintaxe, conversão para SPL, validação no ambiente e testes de evasão antes de ser aprovada.

## Preparar o laboratório

Leia **Case Briefing** e inicie somente a **Lab Machine** da tarefa 2. A sala fornece links para o Splunk e para a aplicação DaC em `/dac-site`; a inicialização pode levar alguns minutos. No Splunk, selecione **All time** e use `index="dac_lab"`. Na aplicação DaC, consulte `README.md`, `threat-intel/incident_report.md`, `docs/environment-routines.md` e os arquivos de cada PR antes de editar. Preserve o cabeçalho e o `logsource` dos arquivos Sigma; os exemplos abaixo mostram apenas a seção `detection` que precisa ser ajustada.

O fluxo em cada PR é: **Files changed → Edit → Commit changes → Conversation → Run checks → Approve → Merge pull request**. Confira o resultado de cada verificação. A flag do PR aparece após o merge. Na instância examinada, os cinco PRs passaram pelos quatro testes; os PRs 1 a 4 foram mesclados. A Lab Machine expirou depois da aprovação do PR 5, e seu merge não respondeu, embora a plataforma tenha aceitado a flag da pergunta e concluído a sala. Se isso ocorrer, reinicie o laboratório para fazer o merge; não interprete a falha de conexão como falha da regra.

### PR 1: execução originada pelo cliente VPN

O agente NetGate cria processos filhos anômalos. A seleção inicial limitada ao executável `NetGateWorker.exe` perde variantes iniciadas por outro processo no mesmo diretório. Selecione a pasta do produto e os filhos de execução ou transferência, sem reduzir a regra ao nome de um processo pai:

```yaml
detection:
  selection:
    ParentImage|contains: '\NetGate\'
    Image|endswith:
      - '\cmd.exe'
      - '\powershell.exe'
      - '\certutil.exe'
      - '\msiexec.exe'
  condition: selection
```

Essa seleção passou pelos quatro checks: 3 TP, 0 FP e 3/3 testes de evasão.

### PR 2: solicitação de replicação de diretório

Pesquise eventos 4662 com direito de replicação `0x100` e os GUIDs **DS-Replication-Get-Changes**. A conta anômala aparece no campo `SubjectUserName`. O filtro de contas de serviço deve conter apenas as identidades de replicação autorizadas documentadas em `environment-routines.md`:

```yaml
detection:
  selection:
    EventID: 4662
    AccessMask: '0x100'
    Properties|contains:
      - 'DS-Replication-Get-Changes'
      - '1131f6aa-9c07-11d1-f79f-00c04fc2dcd2'
      - '1131f6ad-9c07-11d1-f79f-00c04fc2dcd2'
  filter_service_accounts:
    SubjectUserName:
      - 'DC-CHHN01$'
      - 'DC-CHHN02$'
      - 'svc_dirsync'
  condition: selection and not filter_service_accounts
```

O PR 2 passou com 1 TP, 0 FP e 3/3 testes de evasão.

### PR 3: serviço remoto com wrapper SMBexec

O evento 7045 de instalação de serviço contém um caminho administrativo (`ADMIN$`) e um comando encapsulado em `cmd.exe`. Inclua os controladores de domínio e o servidor de backup relevantes; exclua a conta de operações legítima, sem filtrar todo uso de `cmd.exe`:

```yaml
detection:
  selection_service:
    EventID: 7045
    ComputerName:
      - 'DC-CHHN01'
      - 'DC-CHHN02'
      - 'BKP-CHHN01'
    ServiceFileName|contains: '$\'
  selection_wrapper:
    ServiceFileName|contains:
      - 'cmd.exe'
      - '%COMSPEC%'
  filter_itops:
    AccountName: 'svc_itops_exec'
  condition: selection_service and selection_wrapper and not filter_itops
```

O PR 3 passou com 1 TP, 0 FP e 4/4 testes de evasão. Para obter o horário da pergunta, use o campo **Time** da visualização **Events**, pois a coluna `_time` em **Statistics** pode ser mostrada em outro formato:

```spl
index="dac_lab" EventCode=7045 ServiceName="TVXR8F3K"
| table _time ComputerName ServiceName ServiceFileName AccountName
```

### PR 4: destruição de cópias de recuperação

Examine a linha de comando que apaga shadow copies, seu processo pai e outras maneiras de destruir cópias ou impedir recuperação. A seleção precisa reconhecer `wmic`, `diskshadow`, exclusão de catálogos e desativação de recuperação de inicialização. A rotina legítima do agente de backup tem pai e parâmetro próprios:

```yaml
detection:
  selection_shadow:
    CommandLine|contains|all:
      - 'delete'
      - 'shadow'
  selection_diskshadow:
    Image|endswith: '\diskshadow.exe'
  selection_catalog:
    CommandLine|contains|all:
      - 'delete'
      - 'catalog'
  selection_boot:
    CommandLine|contains|all:
      - 'recoveryenabled'
      - 'no'
  filter_backup_admin:
    ParentImage|endswith: '\CHHNBackupAgent.exe'
    CommandLine|contains: '/for='
  condition: 1 of selection_* and not filter_backup_admin
```

O PR 4 passou pelos quatro checks, com 4 TP, 0 FP, 80% de cobertura na validação e 4/4 testes de evasão. O resultado da busca abaixo mostra `CommandLine` e o `ParentCommandLine` exato solicitado pela sala:

```spl
index="dac_lab" shadowcopy
| table _time ComputerName ParentCommandLine CommandLine
```

### PR 5: serviço de payload em diretório de preparação

O atacante instala um serviço cujo executável imita processos centrais do Windows fora de seus diretórios esperados. Combine evento 7045 com diretórios de preparação ou nomes que simulam processos do sistema. As exclusões devem ser específicas para a implantação de patches, para o wrapper autorizado de TI e para o padrão SMBexec que pertence ao PR 3:

```yaml
detection:
  selection:
    EventID: 7045
  selection_staging:
    ServiceFileName|contains:
      - '\Temp\'
      - '\PerfLogs\'
      - '\ProgramData\'
      - '\Users\Public\'
      - '\AppData\'
      - '\Windows\Tasks\'
  selection_masquerading_name:
    ServiceName|contains:
      - 'svchost'
      - 'lsass'
      - 'csrss'
      - 'smss'
      - 'wininit'
      - 'winlogon'
      - 'spoolsv'
      - 'services'
      - 'dllhost'
  selection_masquerading_file:
    ServiceFileName|contains:
      - 'svchost'
      - 'lsass'
      - 'csrss'
      - 'smss'
      - 'wininit'
      - 'winlogon'
      - 'spoolsv'
      - 'services'
      - 'dllhost'
  filter_patchmgmt:
    AccountName: 'svc_patchmgmt'
    ServiceFileName: 'C:\ProgramData\ITOpsPatch\deploy.exe'
  filter_itops:
    AccountName: 'svc_itops_exec'
    ServiceFileName|contains: '\\FS-ITOPS01\ADMIN$\'
  filter_smbexec:
    ServiceFileName|contains|all:
      - 'cmd.exe /Q /c echo'
      - '$\'
      - 'execute.bat'
  condition: selection and (selection_staging or selection_masquerading_name or selection_masquerading_file) and not 1 of filter_*
```

O PR 5 passou com 4 TP, 0 FP e 4/4 testes de evasão. Após obter as flags, encerre a Lab Machine.

## Respostas por pergunta

### Tarefa 1, pergunta 1 — I have reviewed the case briefing and am ready to begin the investigation.

Leia a descrição da ocorrência e confirme o preparo para investigar.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 1 — What is the name of the script downloaded by the attacker using the VPN executable?

No relatório do incidente, siga a etapa em que o executável do NetGate busca o script de segundo estágio. Confira o nome do arquivo nos eventos de criação de processo ou na linha de comando do download.

Resposta: `st...ps1`

### Tarefa 2, pergunta 2 — What is the PR#1 flag?

Ajuste PR 1 com a seleção de processos filhos do NetGate, rode os checks e faça o merge. Copie a flag exibida no PR.

Resposta: `THM{W0r...}`

### Tarefa 2, pergunta 3 — Which account ran the DCSync attack?

No Splunk, filtre o evento 4662 com `AccessMask="0x100"` e propriedade de replicação. Leia o `SubjectUserName` que não pertence às contas de sincronização esperadas.

Resposta: `svc_...`

### Tarefa 2, pergunta 4 — What is the PR#2 flag?

Corrija o PR 2 com seleção de replicação e exclusões restritas a contas autorizadas. Faça os quatro checks, aprove e mescle.

Resposta: `THM{R3p...}`

### Tarefa 2, pergunta 5 — When did the SMBexec execution happen?

Use a busca do evento 7045 apresentada acima. Abra **Events** e copie o conteúdo do campo **Time** com data, hora e milissegundos no formato pedido. Verifique também o host e o nome do serviço, para não usar a hora de um evento vizinho.

Resposta: `03/02/2026 03:4...`

### Tarefa 2, pergunta 6 — What is the PR#3 flag?

Corrija a detecção de serviço remoto do PR 3. Depois de 1 TP, 0 FP e 4/4 testes de evasão, aprove e faça o merge para ler a flag.

Resposta: `THM{N0_B...}`

### Tarefa 2, pergunta 7 — What is the parent command line that was responsible for deleting the shadow copies in the host?

Execute a busca `shadowcopy` acima e copie o valor integral de `ParentCommandLine` no evento cujo filho executa `wmic shadowcopy delete`. Não use `CommandLine` nem reconstrua o caminho manualmente: preserve escapes, redirecionamentos e espaços.

Resposta: `cmd.exe /Q /c echo <cmd> ... > C:\Windows\Temp\execute.bat`

### Tarefa 2, pergunta 8 — What is the PR#4 flag?

Salve a regra que cobre as técnicas de destruição de cópias, valide os testes e faça o merge do PR 4.

Resposta: `THM{Sh4...}`

### Tarefa 2, pergunta 9 — What is the first hostname on which persistence was installed?

No relatório do incidente e nos eventos de instalação de serviços, ordene as instalações de persistência pelo horário. Copie o primeiro `ComputerName` afetado, e não o servidor em que o payload foi preparado.

Resposta: `CHHN-PC...`

### Tarefa 2, pergunta 10 — What is the PR#5 flag?

No PR 5, detecte a instalação do serviço com binário de nome parecido com processo do Windows fora do caminho legítimo. Confirme os quatro checks, aprove, faça o merge e copie a flag.

Resposta: `THM{Sv6...}`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice de forense](README.md)
