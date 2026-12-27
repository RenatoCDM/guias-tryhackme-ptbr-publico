# The Hollow Process

Guia da sala [The Hollow Process](https://tryhackme.com/room/thehollowprocess). A DefenseBox é a estação forense fornecida pela sala; a Lab Machine é o alvo. Faça a investigação por coleta remota, sem abrir uma sessão interativa no alvo.

## Preparação

Inicie a DefenseBox e a Lab Machine. Na DefenseBox, abra PowerShell no diretório do Kansa e use as credenciais de acesso remoto indicadas na sala. Configure o WinRM para confiar apenas no IP atual do alvo e execute a coleta:

```powershell
$Target = 'IP_DA_LAB_MACHINE'
Set-Item WSMan:\localhost\Client\TrustedHosts -Value $Target -Force
Restart-Service WinRM
$cred = Get-Credential
.\kansa.ps1 -Target $Target -Credential $cred -Authentication Negotiate -ModulePath .\Modules
```

O parâmetro `Negotiate` é necessário quando o alvo é acessado pelo IP. O Kansa cria um diretório `Output_<data>`. Abra seus CSVs como UTF-16; na Kali local, se copiar a coleta pelo compartilhamento da DefenseBox, pode examiná-los assim:

```python
import csv

with open('coleta.csv', encoding='utf-16', newline='') as arq:
    for linha in csv.DictReader(arq):
        print(linha)
```

## Resolução

### Tarefa 1, pergunta 1 - I have reviewed the active case briefing and I am ready to begin.

Leia o caso e confirme que consegue acessar a DefenseBox e o diretório do Kansa. Esta pergunta marca somente a preparação.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 1 - Besides the built-in Administrator and the ServiceUser account provided for remote access, which other account is a member of the local Administrators group?

Abra o CSV do módulo `LocalAdmins` e filtre as linhas do grupo local `Administrators`. Descarte `Administrator` e `ServiceUser`, que o enunciado já identifica, e copie o nome da terceira conta.

Resposta: `svc...`

### Tarefa 2, pergunta 2 - What malicious process is currently running on this host? (Format: process.exe)

No `ProcsWMI`, ordene por `Path` ou `ExecutablePath` e procure processos que se passam por componentes do Windows, mas executam a partir de diretórios temporários ou de dados de usuário. Cruze `ProcessName` e `CommandLine` com as tarefas agendadas; envie somente o nome do executável.

Resposta: `svc...`

### Tarefa 2, pergunta 3 - What port is this process listening on?

Anote o PID do processo identificado no `ProcsWMI`. No CSV `Netstat`, filtre o mesmo PID e o estado `LISTENING`. Leia a porta depois dos dois-pontos em `LocalAddress`; não confunda com a porta remota de uma conexão estabelecida.

Resposta: `8...`

### Tarefa 2, pergunta 4 - Which domain seems out of place among the domains being queried by this host?

No `DNSCache`, liste os nomes consultados pelo alvo. Compare os domínios de atualização e telemetria conhecidos com um domínio que imita esse padrão, mas não pertence aos serviços do Windows. Confira se ele aparece no contexto do processo suspeito antes de copiar o FQDN completo.

Resposta: `win...`

### Tarefa 2, pergunta 5 - Two scheduled tasks are related to the malicious activity found on this host. What are their names? (Format: TaskName in alphabetical order, comma-separated)

Em `SchedTasks`, filtre `Execute`, `Arguments` ou `Command` pelo nome do processo suspeito e pela segunda cópia identificada. Anote os `TaskName` das duas tarefas vinculadas a ele, ordene alfabeticamente e una com vírgula e um espaço, conforme o formato da pergunta.

Resposta: `Sys...`

### Tarefa 2, pergunta 6 - What is the name of the WMI event consumer registered to relaunch this malicious process?

Abra `WMIEvtConsumer` e procure o `CommandLineTemplate` que chama o executável suspeito. Confira o filtro e a vinculação do consumidor WMI e copie o campo `Name` do próprio consumidor, não o nome do processo.

Resposta: `Sys...`

### Tarefa 2, pergunta 7 - This process is not what its name suggests. What legitimate Windows binary is it actually a renamed copy of?

Use o [módulo auxiliar de versão](scripts/the-hollow-process/Get-ProcessVersion.ps1) para coletar os metadados dos processos que executam a partir de diretórios temporários ou de dados. Copie-o para `Modules` na DefenseBox e execute `.\kansa.ps1 -Target $Target -Credential $cred -Authentication Negotiate -ModulePath .\Modules\Get-ProcessVersion.ps1`. No CSV, filtre o PID anotado em `ProcsWMI` e compare `OriginalFilename`, `FileDescription` e `ProductName` com o nome atual. O primeiro campo identifica o binário legítimo copiado e renomeado.

Resposta: `pow...`

### Tarefa 2, pergunta 8 - A persistence mechanism exists in a location no built-in Kansa module checks. What value has been set there?

A pista aponta para `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon`, valor `Userinit`. Copie o [módulo auxiliar](scripts/the-hollow-process/Get-Userinit.ps1) para a pasta `Modules` do Kansa na DefenseBox e faça uma coleta pontual pelo mesmo canal WinRM:

```powershell
.\kansa.ps1 -Target $Target -Credential $cred -Authentication Negotiate -ModulePath .\Modules\Get-Userinit.ps1
```

Abra o CSV gerado e copie o valor integral de `Userinit`, preservando vírgulas e caminhos. Compare com o valor padrão para reconhecer o trecho acrescentado.

Resposta: `C:\...`

### Tarefa 2, pergunta 9 - According to this tool’s execution history, what is the second path it was run from, besides the path the process is currently running from?

No CSV `LogUserAssist`, filtre o nome do executável suspeito e compare as entradas de histórico com o `ExecutablePath` atual de `ProcsWMI`. A pergunta pede o outro caminho registrado no histórico; copie-o por inteiro, com letra da unidade e extensão.

Resposta: `C:\...`

### Tarefa 2, pergunta 10 - One service is configured to relaunch this malicious tool if it ever crashes. What is the name of that service?

Abra `SvcFail` e filtre `CmdLine` ou `FailureCommand` pelo executável suspeito. Uma ação de falha reinicia esse programa. Leia o campo `Name` ou `ServiceName` da mesma linha e use o identificador do serviço, não o nome de exibição.

Resposta: `Win...`

Confirme as respostas na sala, verifique 100% e encerre as duas máquinas. Exclua cópias temporárias da coleta na Kali.

## Arquivos auxiliares

- [Get-Userinit.ps1](scripts/the-hollow-process/Get-Userinit.ps1) - módulo Kansa de somente leitura que coleta o valor `Userinit` fora dos módulos padrão.
- [Get-ProcessVersion.ps1](scripts/the-hollow-process/Get-ProcessVersion.ps1) - módulo Kansa de somente leitura que coleta o nome original e os metadados de executáveis em diretórios graváveis.
