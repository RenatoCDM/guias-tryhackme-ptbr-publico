# Conti

[Sala na TryHackMe](https://tryhackme.com/room/contiransomwarehgh) · Challenge · Splunk, Sysmon, Exchange e ransomware

A sala disponibiliza uma instância Splunk em `http://<IP_DA_LAB_MACHINE>:8000`. Inicie somente a Lab Machine e acesse-a pela Kali local conectada à VPN. Antes de buscar, configure o intervalo de tempo para **All time**: os eventos são históricos e o padrão de 24 horas retorna vazio. Faça um inventário com `index=* | stats count by index sourcetype`.

## Arquivos e processos

Filtre Sysmon por `EventCode=11` para arquivos criados. Procure executáveis em diretórios de usuário; uma cópia de `cmd.exe` em `Documents` é a amostra de ransomware. Pesquise a mesma imagem em `EventCode=1` para obter o campo `Hashes` e extrair o MD5. Ainda em `EventCode=11`, agrupe por `TargetFilename` para encontrar a nota de resgate repetida em múltiplas pastas.

Em `EventCode=1`, procure comandos `net user` e `net localgroup` para reconstruir a conta criada e suas permissões. `EventCode=8` (`CreateRemoteThread`) mostra a migração do PowerShell para `unsecapp.exe` e a injeção subsequente em `lsass.exe`. Para cada resposta, confira se a pergunta pede o processo de origem, o de destino ou o caminho completo.

## Web shell e causa inicial

Busque `.aspx` nos comandos e nos logs IIS. O web shell está no caminho de autenticação do OWA. Um evento de `attrib.exe -r` registra o caminho UNC completo do arquivo; copie o campo `CommandLine` diretamente do Splunk, preservando espaços e barras invertidas. Correlacione `/Autodiscover/autodiscover.json` e `/powershell` para entender a exploração do Exchange.

A última pergunta remete ao [aviso sobre operações Conti](https://www.bleepingcomputer.com/news/security/fbi-cisa-and-nsa-warn-of-escalating-conti-ransomware-attacks/) ligado no enunciado. Consulte os três CVEs citados nesse aviso e coloque-os em ordem crescente. Eles não são simplesmente o trio de CVEs conhecido como ProxyShell; o formato da resposta também ajuda a perceber a diferença.

Confirme todas as respostas na sala e desligue a Lab Machine. Nenhum hash, comando completo de resposta ou flag é reproduzido aqui.

## Referência complementar

- [Investigação de Conti no Splunk](https://classroom.anir0y.in/post/thm-room-conti/) — consultas, linha do tempo e interpretação da pergunta sobre CVEs.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Start the attached lab machine. | Pendente |
| 2 | 1 | Can you identify the location of the ransomware? | Pendente |
| 2 | 2 | What is the Sysmon event ID for the related file creation event? | Pendente |
| 2 | 3 | Can you find the MD5 hash of the ransomware? | Pendente |
| 2 | 4 | What file was saved to multiple folder locations? | Pendente |
| 2 | 5 | What was the command the attacker used to add a new user to the compromised system? | Pendente |
| 2 | 6 | The attacker migrated the process for better persistence. What is the migration target (full image path)? | Pendente |
| 2 | 7 | The attacker also injected into a system process to retrieve the hashes.What is the target process image used for getting the system hashes? | Pendente |
| 2 | 8 | What is the web shell the exploit deployed to the system? | Pendente |
| 2 | 9 | What is the command line that executed this web shell? | Pendente |
| 2 | 10 | What three CVEs did this exploit leverage? Provide the answer in ascending order. | Pendente |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
