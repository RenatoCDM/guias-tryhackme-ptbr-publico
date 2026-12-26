# Promotion Night

Guia da sala [Promotion Night](https://tryhackme.com/room/promotionnight). A investigação acompanha um ransomware desde a implantação no domínio até o acesso indevido ao S3. Use a **Lab Machine** e o Splunk fornecidos pela sala; a AttackBox não é necessária para consultas no navegador.

## 1. Implantação do ransomware

No índice `scenario`, localize criações de arquivo do Sysmon (evento 11) e procure um executável suspeito gravado em `Temp`. Depois pesquise esse nome em todos os eventos para recuperar a linha de comando que o copiou de um compartilhamento UNC e o executou. Preserve a sintaxe `\\servidor\compartilhamento\arquivo.exe` na resposta.

```spl
index=scenario EventCode=11
| table _time host Image TargetFilename
| sort _time
```

Nos eventos 12, 13 e 14, filtre o processo suspeito para achar o nome do valor criado em uma chave `Run`. Extraia o hash do processo e consulte um relatório de análise de malware para verificar a extensão acrescentada aos arquivos cifrados. Para a técnica MITRE, examine a linha de comando usada para executar o binário nos demais hosts e classifique o mecanismo de execução remota.

## 2. Reconhecimento, persistência e C2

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

## 3. Movimento lateral e AWS

Use os logons bem-sucedidos do Windows (evento 4624, tipos 3 e 10) para descobrir o computador de origem do acesso ao servidor de salto. Nos comandos associados à DLL, procure leitura de arquivos em compartilhamentos UNC; um arquivo de integração em formato CSV aponta para credenciais de nuvem.

Filtre os eventos CloudTrail e primeiro identifique a conta e o `sourceIPAddress` anômalos. Em seguida, ordene as operações S3 da mesma origem:

```spl
index=scenario sourcetype="aws:cloudtrail"
| table _time sourceIPAddress userIdentity.userName eventName requestParameters.bucketName requestParameters.key
| sort _time
```

`GetObject` indica os objetos acessados; `PutObject` mostra o arquivo colocado no lugar dos removidos. Confirme os nomes exatos e a ordem dos dois objetos sensíveis antes de responder. Encerre a Lab Machine após a última validação.

Referência complementar: [investigação de Raúl Vázquez González](https://citadelcybersec.netlify.app/unraveling-a-ransomware-attack-chain-promotion-night).

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What was the network share path where ransomware was placed? | `\\D...` |
| 1 | 2 | What is the value ransomware created to persist on reboot? | `Bab...` |
| 1 | 3 | What was the most likely extension of the encrypted files? | `.da...` |
| 1 | 4 | Which MITRE technique ID was used to deploy ransomware? | `T10...` |
| 1 | 5 | What ports of SRV-ITFS did the adversary successfully scan? | `135...` |
| 1 | 6 | What is the full path to the malware that performed the Discovery? | `C:\...` |
| 1 | 7 | Which artifact did the adversary create to persist on the beachhead? | `Lan...` |
| 1 | 8 | What is the MD5 hash of the embedded initial shellcode? | `27B...` |
| 1 | 9 | Which C2 framework was used by the adversary in the intrusion? | `Cob...` |
| 1 | 10 | What hostname did the adversary log in from on the beachhead? | `DES...` |
| 1 | 11 | What was the UNC path that likely contained AWS credentials? | `\\S...` |
| 1 | 12 | From which IP address did the adversary access AWS? | `152...` |
| 1 | 13 | Which two sensitive files did the adversary exfiltrate from AWS? | `bet...` |
| 1 | 14 | What file did the adversary upload to S3 in place of the wiped ones? | `YOU...` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
