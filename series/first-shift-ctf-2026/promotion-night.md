# Promotion Night

Guia da sala [Promotion Night](https://tryhackme.com/room/promotionnight). A investigação acompanha um ransomware desde a implantação no domínio até o acesso indevido ao S3. Use a **Lab Machine** e o Splunk fornecidos pela sala; a AttackBox não é necessária para consultas no navegador.

## Preparação: reconstruir a cadeia no Splunk

### Implantação do ransomware

No índice `scenario`, localize criações de arquivo do Sysmon (evento 11) e procure um executável suspeito gravado em `Temp`. Depois pesquise esse nome em todos os eventos para recuperar a linha de comando que o copiou de um compartilhamento UNC e o executou. Preserve a sintaxe `\\servidor\compartilhamento\arquivo.exe` na resposta.

```spl
index=scenario EventCode=11
| table _time host Image TargetFilename
| sort _time
```

Nos eventos 12, 13 e 14, filtre o processo suspeito para achar o nome do valor criado em uma chave `Run`. Extraia o hash do processo e consulte um relatório de análise de malware para verificar a extensão acrescentada aos arquivos cifrados. Para a técnica MITRE, examine a linha de comando usada para executar o binário nos demais hosts e classifique o mecanismo de execução remota.

### Reconhecimento, persistência e C2

Filtre as conexões Sysmon (evento 3) originadas no servidor de salto e destinadas ao servidor de arquivos. Agrupe por porta, excluindo as conexões externas de C2 para enxergar a varredura interna. Conte apenas as portas com conexão bem-sucedida.

```spl
index=scenario EventCode=3 SourceHostname="SRV-JMP.deceptitech.thm"
| stats count by DestinationIp DestinationPort
| sort DestinationIp DestinationPort
```

Pesquise comandos de enumeração de compartilhamentos dirigidos ao servidor de arquivos. Abra os eventos próximos e siga `ParentImage`, `ParentProcessId` e `ProcessId` até a DLL que iniciou o reconhecimento. Busque também `schtasks` para identificar a tarefa criada para persistência.

Nos eventos PowerShell 4104, agrupe os fragmentos pelo `ScriptBlockId` e ordene por `MessageNumber`. Reconstrua o bloco antes de decodificar o shellcode embutido. Uma busca que ajuda a localizar os blocos maiores é:

```spl
index=scenario EventCode=4104
| rex field=_raw "Creating Scriptblock text \((?<parte>\d+) of (?<total>\d+)\):"
| rex field=_raw "(?s)\):\s*(?<trecho>.*?)\s*ScriptBlock ID:"
| sort 0 ScriptBlockId parte
| stats list(trecho) as trechos by ScriptBlockId
| eval bloco=mvjoin(trechos, "")
| eval tamanho=len(bloco)
| table ScriptBlockId tamanho bloco
| sort -tamanho
```

Confira o nome real do campo de ID na sua fonte. No carregador, extraia a string Base64 e aplique **From Base64**, depois **XOR com a chave decimal 35** no CyberChef. Calcule o MD5 **dos bytes resultantes**, não da representação Base64. Compare a comunicação externa e os indicadores do carregador com relatórios de inteligência para reconhecer o framework C2.

### Movimento lateral e AWS

Use os logons bem-sucedidos do Windows (evento 4624, tipos 3 e 10) para descobrir o computador de origem do acesso ao servidor de salto. Nos comandos associados à DLL, procure leitura de arquivos em compartilhamentos UNC; um arquivo de integração em formato CSV aponta para credenciais de nuvem.

Filtre os eventos CloudTrail e primeiro identifique a conta e o `sourceIPAddress` anômalos. Em seguida, ordene as operações S3 da mesma origem:

```spl
index=scenario sourcetype="aws:cloudtrail"
| table _time sourceIPAddress userIdentity.userName eventName requestParameters.bucketName requestParameters.key
| sort _time
```

`GetObject` indica os objetos acessados; `PutObject` mostra o arquivo colocado no lugar dos removidos. Confirme os nomes exatos e a ordem dos dois objetos sensíveis antes de responder.

## Tarefa 1, pergunta 1 - What was the network share path where ransomware was placed?

No evento Sysmon 11 que gravou o executável suspeito em `Temp`, copie o nome do arquivo. Pesquise esse nome em `index=scenario` e leia o caminho UNC na linha de comando que o copiou antes da execução.

Resposta: `\\D...`

## Tarefa 1, pergunta 2 - What is the value ransomware created to persist on reboot?

Filtre os eventos Sysmon 12–14 pelo executável da pergunta 1 e por `Run`. Leia o nome do valor de Registro criado para iniciar a carga no próximo logon.

Resposta: `Bab...`

## Tarefa 1, pergunta 3 - What was the most likely extension of the encrypted files?

Extraia o hash do processo de ransomware dos eventos e consulte um relatório de análise do mesmo binário. Compare os nomes dos arquivos cifrados e anote o sufixo acrescentado, com o ponto inicial.

Resposta: `.da...`

## Tarefa 1, pergunta 4 - Which MITRE technique ID was used to deploy ransomware?

Abra a linha de comando que lançou o executável nos demais hosts. Classifique na ATT&CK o mecanismo de execução remota observado e copie o ID da técnica, sem confundi-lo com a técnica de criptografia.

Resposta: `T10...`

## Tarefa 1, pergunta 5 - What ports of SRV-ITFS did the adversary successfully scan?

Na consulta Sysmon 3 da preparação, restrinja `DestinationIp` ao `SRV-ITFS` e leia os valores distintos de `DestinationPort` das conexões concluídas. Descarte a conexão externa de C2.

Resposta: `135...`

## Tarefa 1, pergunta 6 - What is the full path to the malware that performed the Discovery?

Pesquise a enumeração de compartilhamentos dirigida a `SRV-ITFS` e siga `ParentProcessId` e `ParentImage` até o processo ou DLL que a iniciou. Copie o caminho integral do artefato malicioso exibido no evento.

Resposta: `C:\...`

## Tarefa 1, pergunta 7 - Which artifact did the adversary create to persist on the beachhead?

Em `index=scenario`, filtre as criações de processo cujo comando contém `schtasks`. Leia o nome da tarefa criada no host inicial e confirme o executável apontado pela ação.

Resposta: `Lan...`

## Tarefa 1, pergunta 8 - What is the MD5 hash of the embedded initial shellcode?

Reúna os fragmentos PowerShell 4104 pelo `ScriptBlockId` e ordene por `MessageNumber` como na consulta da preparação. Extraia a Base64 do carregador, aplique **From Base64** e **XOR decimal 35**; calcule o MD5 dos bytes decodificados.

Resposta: `27B...`

## Tarefa 1, pergunta 9 - Which C2 framework was used by the adversary in the intrusion?

Compare os indicadores da carga decodificada e a comunicação externa dos eventos Sysmon 3 com relatórios de inteligência. O nome do framework que corresponde aos dois conjuntos de evidências resolve a pergunta.

Resposta: `Cob...`

## Tarefa 1, pergunta 10 - What hostname did the adversary log in from on the beachhead?

Nos eventos Windows 4624 do servidor de salto, examine os logons bem-sucedidos de tipo 3 e 10 no início da cadeia. Leia o campo de estação de origem, distinguindo-o do `host` que recebeu o logon.

Resposta: `DES...`

## Tarefa 1, pergunta 11 - What was the UNC path that likely contained AWS credentials?

Nos comandos associados à DLL de descoberta, procure leituras de arquivos `\\servidor\compartilhamento`. O caminho UNC do CSV de integração com a nuvem é a evidência pedida.

Resposta: `\\S...`

## Tarefa 1, pergunta 12 - From which IP address did the adversary access AWS?

Na busca `index=scenario sourcetype="aws:cloudtrail"`, filtre a identidade comprometida e observe `sourceIPAddress` dos eventos anômalos. Copie o IP que realiza as operações S3 da cadeia.

Resposta: `152...`

## Tarefa 1, pergunta 13 - Which two sensitive files did the adversary exfiltrate from AWS?

Restrinja os eventos CloudTrail ao IP da pergunta 12 e a `eventName=GetObject`. Leia `requestParameters.key` dos dois objetos sensíveis e mantenha a ordem solicitada.

Resposta: `bet...`

## Tarefa 1, pergunta 14 - What file did the adversary upload to S3 in place of the wiped ones?

No mesmo conjunto CloudTrail, localize `eventName=PutObject` após as leituras e confira `requestParameters.key`. Esse é o nome do arquivo colocado no bucket.

Resposta: `YOU...`

Encerre a Lab Machine após validar as respostas.

Referência complementar: [investigação de Raúl Vázquez González](https://citadelcybersec.netlify.app/unraveling-a-ransomware-attack-chain-promotion-night).

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
