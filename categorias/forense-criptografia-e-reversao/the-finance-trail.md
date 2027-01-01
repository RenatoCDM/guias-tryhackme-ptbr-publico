# The Finance Trail

- Sala: [TryHackMe - The Finance Trail](https://tryhackme.com/room/thefinancetrail)
- Categoria: forense, criptografia e engenharia reversa
- Técnicas: correlação de email, Nginx, Sysmon, Suricata, Windows Filtering Platform e SMB no Splunk.

## Preparação

Leia a aba **Active Case** no Operations Hub da Tarefa 1 e marque o briefing como concluído. Inicie somente a **Lab Machine** da Tarefa 2. A própria sala fornece o link web para o Splunk; VPN e AttackBox não são necessárias. Aguarde a inicialização do serviço se o link mostrar erro 502 por alguns instantes.

No **Search & Reporting**, use o período **All time** em todas as consultas. Confira os tipos de fonte antes de filtrar:

```spl
index=* | stats count by sourcetype
```

As fontes relevantes são `finance:mail:rfc822`, `finance:web:nginx:json`, `finance:windows:xml` e `finance:network:suricata:json`; os logs de Postfix e Samba complementam a trilha. Ao identificar a máquina e o IP da visita ao site externo, substitua `<HOST>` e `<IP>` nas consultas seguintes. Use `_raw` quando precisar conferir o registro completo, mas prefira `table` com os campos relevantes para comparar eventos.

## Tarefa 1, pergunta 1 - I have reviewed the active case briefing and I am ready to begin.

Leia o briefing em **Active Case** no Operations Hub e confirme a tarefa na sala.

Resposta: sem entrada; clique em **Check**.

## Tarefa 2, pergunta 1 - The finance employee's workstation ran a program from inside a downloaded ZIP. Find the delivered email whose sender domain also hosted that ZIP. What is its Message-ID, without angle brackets?

Procure os emails sobre a atualização do *disclosure schedule*:

```spl
sourcetype="finance:mail:rfc822" "Disclosure"
| table _time message_id _raw
```

Compare remetente, destinatário e URL com o download registrado no Nginx:

```spl
sourcetype="finance:web:nginx:json" "/downloads/Disclosure_Schedule_Update.zip"
| table _time server_name client_ip uri status referer
```

O email correto foi entregue à pessoa cuja estação baixou o ZIP, e o domínio do remetente coincide com `server_name` do GET bem-sucedido. Outro email de escritório jurídico cita o mesmo tema, mas não pertence à cadeia do download. Copie o `message_id` do evento correto sem `<` e `>`.

Resposta: `202...`

## Tarefa 2, pergunta 2 - After the lure email arrived, which parent executable launched the browser process that opened the external review site? Give the .exe filename.

Use o `client_ip` do GET para localizar o `host` correspondente nos eventos Windows da mesma faixa de horário. Filtre as criações de processo Sysmon **Event ID 1** que mencionam `chrome.exe`:

```spl
sourcetype="finance:windows:xml" host="<HOST>" "<EventID>1" "chrome.exe"
| rex field=_raw "<Data Name='Image'>(?<image>[^<]+)"
| rex field=_raw "<Data Name='ParentImage'>(?<parent>[^<]+)"
| table _time image parent
```

Escolha a primeira instância do Chrome, imediatamente anterior ao GET externo. As instâncias seguintes são filhas do próprio Chrome; a primeira mostra o aplicativo que o lançou. Informe apenas o nome `.exe` do `ParentImage`.

Resposta: `Van...`

## Tarefa 2, pergunta 3 - On the affected workstation, what SHA-256 did Sysmon's file-stream hash event record when Chrome saved the ZIP that contained the executed loader?

Examine os eventos Sysmon **ID 15**, de hash de stream, que referenciam o ZIP:

```spl
sourcetype="finance:windows:xml" host="<HOST>" "<EventID>15" "Disclosure_Schedule_Update.zip"
| rex field=_raw "<Data Name='Image'>(?<image>[^<]+)"
| rex field=_raw "<Data Name='Hash'>(?<hash>[^<]+)"
| table _time image hash
```

Há registros do Chrome, do Explorer e do executável extraído. Selecione o hash na linha em que `Image` termina em `chrome.exe`; remova o prefixo `SHA256=` antes de responder. O hash do Explorer/loader não é o hash do download solicitado.

Resposta: `98D...`

## Tarefa 2, pergunta 4 - What SHA-256 do the extracted loader and installed sync client share in their process-creation events?

Compare os eventos Sysmon **ID 1** do executável extraído do ZIP e do cliente instalado no perfil da usuária:

```spl
sourcetype="finance:windows:xml" host="<HOST>" "<EventID>1" ("ledgerdrop.exe" OR "VantaraSync.exe")
| rex field=_raw "<Data Name='Image'>(?<image>[^<]+)"
| rex field=_raw "<Data Name='Hashes'>(?<hashes>[^<]+)"
| table _time image hashes
```

Leia as linhas em que `Image` é cada um dos dois executáveis. Ambos trazem o mesmo `SHA256=`. Use somente os 64 caracteres hexadecimais depois desse prefixo.

Resposta: `AAD...`

## Tarefa 2, pergunta 5 - Which scheduled task belongs to the loader's process lineage, not routine document syncing? Omit the leading backslash.

Inspecione as criações de `schtasks.exe` no mesmo host:

```spl
sourcetype="finance:windows:xml" host="<HOST>" "<EventID>1" "schtasks.exe"
| rex field=_raw "<Data Name='CommandLine'>(?<command>[^<]+)"
| rex field=_raw "<Data Name='ParentImage'>(?<parent>[^<]+)"
| table _time command parent
```

Separe a tarefa legítima do cliente documental da tarefa criada pelo `ledgerdrop.exe` extraído do ZIP. A linha maliciosa tem esse loader como `ParentImage` e usa `/TR` para iniciar o `VantaraSync.exe` instalado. Leia o nome após `/TN`, sem barra invertida inicial.

Resposta: `Van...`

## Tarefa 2, pergunta 6 - The sync client did not call out the moment it started. How many seconds passed between its Sysmon process-creation UtcTime and its first command-and-control (C2) callback in the Nginx web log, rounded to the nearest second?

No evento Sysmon **ID 1** do `VantaraSync.exe`, anote `UtcTime` da criação do processo:

```spl
sourcetype="finance:windows:xml" host="<HOST>" "<EventID>1" "VantaraSync.exe"
| rex field=_raw "<Data Name='Image'>(?<image>[^<]+)"
| rex field=_raw "<Data Name='UtcTime'>(?<utc>[^<]+)"
| table _time utc image
```

No Nginx, localize o primeiro callback externo de `VantaraSync/4.1`, ordenando pelo horário:

```spl
sourcetype="finance:web:nginx:json" client_ip="<IP>" "VantaraSync/4.1"
| sort 0 _time
| table _time server_name uri status user_agent
```

Subtraia o `UtcTime` do processo do horário do primeiro `/sync/v4/check` externo. Nesta captura, a criação foi às `02:33:25.981` UTC e o primeiro callback aparece às `02:34:13`; arredonde a diferença ao segundo mais próximo.

Resposta: `4...`

## Tarefa 2, pergunta 7 - For the loader-installed sync client's first successful callback from the affected workstation, which local TCP source port appears in both Suricata HTTP and the Windows Filtering Platform (WFP) allowed-connection event?

Ache o primeiro callback com HTTP bem-sucedido na Suricata:

```spl
sourcetype="finance:network:suricata:json" event_type=http src_ip="<IP>" "sync/v4/check"
| sort 0 _time
| table _time src_ip src_port dest_ip dest_port http.hostname http.status
```

O valor pedido é `src_port` da primeira linha de sucesso, não `dest_port=80`. Confirme o mesmo número no evento de conexão permitida **Windows Event ID 5156** da estação:

```spl
sourcetype="finance:windows:xml" host="<HOST>" "<EventID>5156" "<PORTA>"
| rex field=_raw "<Data Name='Application'>(?<application>[^<]+)"
| rex field=_raw "<Data Name='SourcePort'>(?<source_port>[^<]+)"
| rex field=_raw "<Data Name='DestAddress'>(?<dest_address>[^<]+)"
| table _time application source_port dest_address
```

Verifique que `application` é o sync instalado e `dest_address` é o mesmo servidor do fluxo Suricata.

Resposta: `506...`

## Tarefa 2, pergunta 8 - In Splunk, find the Suricata HTTP event for the affected workstation’s request to the backup hostname api-lawsoncdn.net. What HTTP status code did the backup server return? Enter the three-digit code.

No resultado da busca Suricata da pergunta anterior, observe a tentativa ao hostname alternativo `api-lawsoncdn.net`. A requisição ocorre depois de uma falha HTTP no hostname principal, no mesmo caminho `/sync/v4/check`. Leia `http.status` da linha do **backup**, sem confundi-la com o status da linha primária.

Resposta: `2...`

## Tarefa 2, pergunta 9 - Find the PowerShell process that created the archive later written to the share. In that workstation's captured Sysmon process-creation history, which executable last used its process ID before PowerShell started? Give the .exe filename.

Encontre o ZIP criado por PowerShell no diretório `Documents` da usuária por meio do Sysmon **ID 11**:

```spl
sourcetype="finance:windows:xml" host="<HOST>" "<EventID>11" ".zip"
| rex field=_raw "<Data Name='TargetFilename'>(?<file>[^<]+)"
| rex field=_raw "<Data Name='Image'>(?<image>[^<]+)"
| rex field=_raw "<Data Name='ProcessId'>(?<pid>[^<]+)"
| rex field=_raw "<Data Name='UtcTime'>(?<utc>[^<]+)"
| table _time utc image pid file
```

Não escolha o ZIP da isca em `Temp`: o arquivo de staging foi criado em `Documents` por `powershell.exe`. Anote seu `pid` e busque o histórico de criação de processos **ID 1** com esse mesmo número no host:

```spl
sourcetype="finance:windows:xml" host="<HOST>" "<EventID>1" "<Data Name='ProcessId'><PID>"
| rex field=_raw "<Data Name='Image'>(?<image>[^<]+)"
| rex field=_raw "<Data Name='UtcTime'>(?<utc>[^<]+)"
| table utc image
| sort utc
```

O PID foi reutilizado. Informe o nome do executável da última linha **anterior** ao início do PowerShell; não é o processo pai do PowerShell.

Resposta: `ele...`

## Tarefa 2, pergunta 10 - The attacker staged an archive on the workstation and then moved it to the file server. How many whole seconds passed between the archive’s Sysmon file-creation UtcTime and its successful SMB2 WRITE in Suricata?

Da criação do ZIP em `Documents` na pergunta 9, guarde o `UtcTime`. Na Suricata, isole a escrita SMB bem-sucedida para o nome desse arquivo:

```spl
sourcetype="finance:network:suricata:json" "<NOME_DO_ZIP>" event_type=smb smb.command="SMB2_COMMAND_WRITE" smb.status="STATUS_SUCCESS"
| table timestamp event_type smb.command smb.status
```

Use o `timestamp` completo da linha `event_type=smb`; um evento vizinho `fileinfo` também menciona `SMB2_COMMAND_WRITE`, mas não é o evento solicitado. Nesta captura, a criação ocorreu em `02:53:29.688` UTC e a escrita em `02:53:40.986626` UTC. Calcule a diferença e informe apenas os segundos inteiros transcorridos.

Resposta: `1...`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice de forense, criptografia e engenharia reversa](README.md)
