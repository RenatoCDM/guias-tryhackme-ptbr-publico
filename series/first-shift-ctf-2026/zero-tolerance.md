# Zero Tolerance

Guia da sala [Zero Tolerance](https://tryhackme.com/room/zerotolerance). Reconstrua a cadeia de ataque com os logs do Splunk e a coleta KAPE indicada na tarefa. Use a Kali local para abrir o arquivo `Artifacts.7z`; não é preciso iniciar a AttackBox.

## Preparação: identificar a entrada

Inicie apenas a **Lab Machine** e aguarde o Splunk carregar. Liste os hosts e investigue eventos de criação de processo, conexões e arquivos no horário do alerta. Pesquise o processo `mshta.exe`, sua linha de comando e seu processo pai. A ligação com `explorer.exe` sugere que o usuário abriu um atalho ou arquivo apresentado como documento. Na coleta KAPE, confira o conteúdo de `Downloads`, os atalhos `.lnk` e os registros de arquivo baixado. Distinga o arquivo que o usuário abriu do executável legítimo usado para executar o código. Classifique a ação pela subtécnica **User Execution: Malicious File** do MITRE ATT&CK.

Consultas iniciais úteis:

```spl
index=* EventCode=1 (Image="*\\mshta.exe" OR ParentImage="*\\mshta.exe")
| table _time host Image ParentImage CommandLine ProcessId ParentProcessId
| sort _time
```

```spl
index=* EventCode=3
| stats count by host Image DestinationIp DestinationPort
| sort -count
```

### Seguir a execução e a persistência

Use o endereço externo e o processo de beaconing para voltar aos eventos de criação de processo e alteração de registro. Filtre os eventos Sysmon 12, 13 e 14; observe os valores de `Run` ou `RunOnce` criados pelo mesmo processo. Depois procure os blocos PowerShell 4104 e as linhas de comando relacionadas a despejo de credenciais e mudanças no Microsoft Defender. Registre a ferramenta e o parâmetro conforme aparecem nos eventos.

Para o movimento lateral, correlacione o processo de administração remota com o PID da criação do processo. Nos eventos de autenticação 4624 do host de destino, encontre o primeiro logon bem-sucedido vindo da estação inicial. Confira o fuso e use o formato de data solicitado pela sala.

### Analisar a coleta no servidor

Na árvore KAPE do servidor de backup, examine o script PowerShell em `C/Windows/Temp`. A variável `$extensions` mostra a ordem das extensões procuradas; leia os quatro primeiros itens. Mais abaixo, o script define o nome do arquivo compactado e troca a extensão `.zip` por `.dat`. Combine esse nome com o diretório temporário do usuário que executou o script e confirme no sistema de arquivos coletado.

Uma busca local ajuda a encontrar o script e o artefato de staging:

```bash
find . -type f \( -name 'Setup-BackupServer.ps1' -o -name 'sysbackup_*.dat' \)
```

## Tarefa 1, pergunta 1 - What is the hostname where the Initial Access occurred?

Na busca Sysmon 1 por `mshta.exe` da preparação, leia `host` no evento em que `explorer.exe` iniciou o LOLBin. Confirme que o mesmo host aparece nas primeiras conexões da cadeia.

Resposta: `JP-...`

## Tarefa 1, pergunta 2 - What MITRE subtechnique ID describes the initial code execution on the beachhead?

Correlacione o processo `mshta.exe` com o arquivo aberto pelo usuário na coleta KAPE. Na ATT&CK, leia o identificador da subtécnica **User Execution: Malicious File**.

Resposta: `T12...`

## Tarefa 1, pergunta 3 - What is the full path of the malicious file that led to Initial Access?

Na coleta KAPE do host inicial, examine `Downloads`, o atalho `.lnk` e seu destino. Copie o caminho completo do arquivo malicioso apresentado ao usuário, sem substituí-lo pelo caminho de `mshta.exe`.

Resposta: `C:\...`

## Tarefa 1, pergunta 4 - What is the full path to the LOLBin abused by the attacker for Initial Access?

No mesmo evento Sysmon 1, leia o campo `Image` do processo `mshta.exe`. O caminho integral desse executável legítimo é a resposta, distinto do arquivo da pergunta 3.

Resposta: `C:\...`

## Tarefa 1, pergunta 5 - What is the IP address of the attacker's Command & Control server?

Na busca Sysmon 3 da preparação, filtre conexões do processo de beaconing após o acesso inicial. Leia `DestinationIp` da conexão externa recorrente, descartando endereços internos de movimento lateral.

Resposta: `10....`

## Tarefa 1, pergunta 6 - What is the full path of the process responsible for the C2 beaconing?

No evento Sysmon 3 com o IP da pergunta 5, leia `Image` e volte aos eventos Sysmon 1 pelo `ProcessId` para confirmar a linha de comando do mesmo processo.

Resposta: `C:\...`

## Tarefa 1, pergunta 7 - What is the full path, modified for Persistence on the beachhead host?

Filtre Sysmon 12–14 no host inicial e siga `TargetObject` do valor `Run` ou `RunOnce` alterado pelo processo malicioso. Copie o caminho completo da chave modificada.

Resposta: `HKC...`

## Tarefa 1, pergunta 8 - What tool and parameter did the threat actor use for credential dumping?

Nos blocos PowerShell 4104 e nos eventos de criação de processo, procure a operação que lê credenciais do sistema. Registre o nome da ferramenta e o parâmetro usado exatamente como aparecem na linha de comando.

Resposta: `Inv...`

## Tarefa 1, pergunta 9 - The threat actor executed a command to evade defenses. What security parameter did they attempt to change?

Ainda nos blocos 4104, localize o comando que altera o Microsoft Defender. Leia o nome literal do parâmetro de configuração que o comando tentou mudar.

Resposta: `Dis...`

## Tarefa 1, pergunta 10 - The threat actor used a tool to execute remote commands on other machines. What is the process ID (PID) that executed the remote command?

Filtre o evento Sysmon 1 da ferramenta de administração remota e siga `ProcessId` do processo que executou o comando no host de destino. Não use o PID do processo pai no host inicial.

Resposta: `6...`

## Tarefa 1, pergunta 11 - At what time did the threat actor pivot from the beachhead to another system?

No host de destino, encontre o primeiro evento 4624 bem-sucedido cuja origem é o host da pergunta 1 e cujo horário sucede a execução remota. Leia o timestamp do evento no fuso usado pela sala.

Resposta: `202...`

## Tarefa 1, pergunta 12 - What is the full path of the PowerShell script used by the threat actor to collect data?

Na árvore KAPE do servidor de backup, localize `Setup-BackupServer.ps1` sob `C/Windows/Temp`. Confirme no evento 4104 ou na linha de comando que esse é o script executado e copie seu caminho Windows completo.

Resposta: `C:\...`

## Tarefa 1, pergunta 13 - What are the first 4 file extensions targeted by this script for exfiltration?

Abra o script da pergunta 12 e leia os primeiros quatro itens da variável `$extensions`, preservando a ordem e os pontos iniciais.

Resposta: `.ba...`

## Tarefa 1, pergunta 14 - What is the full path to the staged file containing collected files?

No mesmo script, encontre o nome do arquivo compactado e a troca de `.zip` por `.dat`. Combine-o com o diretório temporário da conta que executou o script e confira o arquivo resultante na coleta KAPE.

Resposta: `C:\...`

Valide cada resposta no TryHackMe. Encerre a Lab Machine e remova a cópia local dos artefatos ao terminar.

Referência complementar: [análise de 0xOG](https://systemweakness.com/first-shift-ctf-zero-tolerance-tryhackme-de597acc0ea5).

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
