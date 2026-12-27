# Conti

[Sala na TryHackMe](https://tryhackme.com/room/contiransomwarehgh) · Challenge · Splunk, Sysmon, Exchange e ransomware

## Preparação

Inicie somente a Lab Machine e abra o Splunk em `http://<IP_DA_LAB_MACHINE>:8000` pela Kali local conectada à VPN. Ajuste o intervalo de busca para **All time**: os eventos são históricos e o padrão de 24 horas pode retornar vazio. Identifique os dados disponíveis com `index=* | stats count by index sourcetype`. Use o `index` que contém Sysmon e o que contém IIS nas buscas a seguir.

## Resolução

### Tarefa 1, pergunta 1 - Start the attached lab machine.

Inicie a Lab Machine, espere o Splunk responder e confirme que as buscas retornam eventos. A pergunta só registra essa preparação.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 1 - Can you identify the location of the ransomware?

Procure criações de executáveis pelo Sysmon: `index=* EventCode=11 TargetFilename="*\\Users\\*\\Documents\\*.exe" | table _time Image TargetFilename`. Correlacione o arquivo criado com a execução posterior pelo nome de `Image` em `EventCode=1`. Copie o caminho completo de `TargetFilename` correspondente à amostra.

Resposta: `C:\...`

### Tarefa 2, pergunta 2 - What is the Sysmon event ID for the related file creation event?

Abra o evento que criou a amostra da pergunta anterior e leia seu `EventCode`. Confira na descrição do Sysmon que o tipo de evento é **FileCreate**, para não confundi-lo com a execução do processo.

Resposta: `1...`

### Tarefa 2, pergunta 3 - Can you find the MD5 hash of the ransomware?

Busque a execução da imagem identificada: `index=* EventCode=1 Image="*\\Users\\*\\Documents\\*.exe" | table _time Image Hashes`. No campo `Hashes`, separe o par rotulado `MD5=` dos outros algoritmos e use apenas os 32 dígitos hexadecimais pedidos.

Resposta: `290...`

### Tarefa 2, pergunta 4 - What file was saved to multiple folder locations?

Em `EventCode=11`, extraia o nome de cada `TargetFilename` e conte em quantos caminhos distintos aparece. Uma busca possível é `index=* EventCode=11 | rex field=TargetFilename "(?<nome>[^\\\\]+)$" | stats dc(TargetFilename) as locais by nome | sort - locais`. Inspecione os eventos do nome repetido e confirme que pertencem à mesma atividade de ransomware.

Resposta: `rea...`

### Tarefa 2, pergunta 5 - What was the command the attacker used to add a new user to the compromised system?

Filtre criações de processos cuja linha de comando contenha `net user`: `index=* EventCode=1 CommandLine="*net user*" | table _time ParentImage Image CommandLine`. Localize a execução que cria a conta, distinguindo-a de consultas de usuário e de alterações de grupo. Copie o valor integral de `CommandLine`, com argumentos e espaços.

Resposta: `net...`

### Tarefa 2, pergunta 6 - The attacker migrated the process for better persistence. What is the migration target (full image path)?

Em `EventCode=8` (`CreateRemoteThread`), filtre os eventos próximos da criação da conta e da execução do payload. Compare `SourceImage` e `TargetImage` e siga a primeira passagem do processo atacante para outro processo. A resposta é o **`TargetImage` completo** desse evento, não o nome do processo de origem.

Resposta: `C:\...`

### Tarefa 2, pergunta 7 - The attacker also injected into a system process to retrieve the hashes.What is the target process image used for getting the system hashes?

Continue a linha do tempo de `EventCode=8` a partir do processo de destino anterior. Procure a próxima injeção em processo do sistema e confira o `TargetImage` contra os eventos imediatamente posteriores de acesso a credenciais. Copie o caminho completo desse segundo destino.

Resposta: `C:\...`

### Tarefa 2, pergunta 8 - What is the web shell the exploit deployed to the system?

Pesquise arquivos ASPX criados e requisições IIS para o caminho de autenticação do OWA. Por exemplo: `index=* ".aspx" | table _time sourcetype TargetFilename cs_uri_stem CommandLine`. Correlacione o mesmo nome de arquivo entre gravação e acesso HTTP; envie somente o nome da web shell, sem diretórios.

Resposta: `i3g...`

### Tarefa 2, pergunta 9 - What is the command line that executed this web shell?

Use o nome de arquivo da pergunta anterior para restringir `EventCode=1`: `index=* EventCode=1 CommandLine="*aspx*" | table _time Image CommandLine`. Ache a operação que manipula o caminho UNC do arquivo no Exchange e copie o campo `CommandLine` exatamente como registrado, incluindo espaços e barras invertidas. Não monte o comando a partir de trechos de eventos diferentes.

Resposta: `att...`

### Tarefa 2, pergunta 10 - What three CVEs did this exploit leverage? Provide the answer in ascending order.

A pergunta remete ao [aviso sobre operações Conti](https://www.bleepingcomputer.com/news/security/fbi-cisa-and-nsa-warn-of-escalating-conti-ransomware-attacks/) ligado no enunciado. Leia a seção de vulnerabilidades exploradas, extraia os três identificadores CVE citados e ordene-os numericamente. Verifique a lista no próprio aviso, pois não basta assumir o trio normalmente associado a ProxyShell.

Resposta: `CVE...`

Depois de confirmar as dez respostas no TryHackMe, encerre a Lab Machine.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; as buscas estão no próprio texto.

## Referência complementar

- [Investigação de Conti no Splunk](https://classroom.anir0y.in/post/thm-room-conti/) - consultas e interpretação da linha do tempo.
