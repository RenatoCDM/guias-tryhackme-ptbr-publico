# The Hollow Process

Guia da sala [The Hollow Process](https://tryhackme.com/room/thehollowprocess). A DefenseBox é a estação forense fornecida pela sala. A Lab Machine é o alvo; interaja com ela somente por coleta remota com Kansa, sem abrir sessão interativa no alvo.

## Preparação e coleta

Inicie a DefenseBox e a Lab Machine. Na DefenseBox, abra PowerShell no diretório do Kansa indicado na sala. Configure o WinRM para confiar apenas no IP atual do alvo, reinicie o serviço e construa o objeto de credencial com os dados exibidos na sala. Execute `kansa.ps1` com `-Target`, `-Credential`, `-Authentication Negotiate` e `-ModulePath ./Modules`. O parâmetro Negotiate é necessário quando o alvo é acessado por IP, pois Kerberos isoladamente exige um nome de host válido.

O Kansa grava um diretório `Output_<data>`. Inspecione os CSVs em UTF-16. Na Kali local, se estiver conectada à VPN, é possível copiar a saída pelo compartilhamento da DefenseBox e analisar com Python:

```python
import csv

with open('coleta.csv', encoding='utf-16', newline='') as arq:
    for linha in csv.DictReader(arq):
        print(linha)
```

## Correlação dos indicadores

Leia `LocalAdmins` para encontrar a conta adicional. Em `ProcsWMI`, filtre executáveis em diretórios temporários e observe `ProcessName`, `Path` e `CommandLine`. Cruze o PID com `Netstat` para identificar a porta. Em `DNSCache`, compare os domínios consultados com os serviços legítimos do Windows.

Em `SchedTasks`, procure tarefas que executam o mesmo binário, inclusive a cópia em outro diretório. Ordene os nomes antes de enviar a resposta. Em `WMIEvtConsumer`, localize o consumidor cujo `CommandLineTemplate` relança o processo. O processo se apresenta como serviço do Windows, mas seus argumentos e o hash podem revelar qual binário legítimo foi renomeado.

O módulo `LogUserAssist` registra uma segunda localização do executável. Em `SvcFail`, procure ações de falha com `CmdLine` apontando para o mesmo programa; esse campo revela o serviço de persistência. A pista de registro refere-se ao valor `Userinit` em `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon`, que não faz parte da coleta padrão. Crie um módulo Kansa de leitura do valor ou colete esse artefato pela estação forense, preservando o acesso remoto de somente leitura. Compare o valor com o caminho padrão e observe o executável acrescentado após as vírgulas.

## Finalização

Confirme cada resposta na sala com alguns segundos de intervalo. Verifique o progresso de 100%, desligue as duas máquinas e apague cópias locais temporárias da coleta. Os indicadores e respostas completas ficam fora deste guia.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | I have reviewed the active case briefing and I am ready to begin. | Pendente |
| 2 | 1 | Besides the built-in Administrator and the ServiceUser account provided for remote access, which other account is a member of the local Administrators group? | Pendente |
| 2 | 2 | What malicious process is currently running on this host? (Format: process.exe) | Pendente |
| 2 | 3 | What port is this process listening on? | Pendente |
| 2 | 4 | Which domain seems out of place among the domains being queried by this host? | Pendente |
| 2 | 5 | Two scheduled tasks are related to the malicious activity found on this host. What are their names? (Format: TaskName in alphabetical order, comma-separated) | Pendente |
| 2 | 6 | What is the name of the WMI event consumer registered to relaunch this malicious process? | Pendente |
| 2 | 7 | This process is not what its name suggests. What legitimate Windows binary is it actually a renamed copy of? | Pendente |
| 2 | 8 | A persistence mechanism exists in a location no built-in Kansa module checks. What value has been set there? | Pendente |
| 2 | 9 | According to this tool’s execution history, what is the second path it was run from, besides the path the process is currently running from? | Pendente |
| 2 | 10 | One service is configured to relaunch this malicious tool if it ever crashes. What is the name of that service? | Pendente |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
