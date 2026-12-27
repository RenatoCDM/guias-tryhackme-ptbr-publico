# Forensics

[Sala na TryHackMe](https://tryhackme.com/room/forensics) · Challenge · Volatility e memória

## Preparação

Baixe `victim.zip` da tarefa 1, extraia `victim.raw` na Kali e compare o MD5 do arquivo **descompactado** ao valor da sala. Não é preciso iniciar Lab Machine. Nos comandos, substitua `<FAMILIA>` pelo prefixo de plugins compatível com a imagem; use o perfil sugerido por `imageinfo` se recorrer ao Volatility 2 para ShellBags.

```bash
unzip victim.zip
md5sum victim.raw
volatility -f victim.raw imageinfo
```

## Resolução

### Tarefa 1, pergunta 1 - Download the victim.zip

Use **Download Task Files** na sala, extraia o arquivo e confirme o MD5 de `victim.raw` antes de começar. Esta etapa registra apenas a preparação.

Resposta: sem entrada; clique em **Check**.

### Tarefa 1, pergunta 2 - What is the Operating System of this Dump file? (OS name)

Execute o plugin de informações da imagem, por exemplo `vol -f victim.raw <FAMILIA>.info`, e compare a família de plugins aceita, o banner e os processos típicos. Envie só o nome do sistema operacional, sem versão nem arquitetura.

Resposta: `win...`

### Tarefa 1, pergunta 3 - What is the PID of SearchIndexer?

Liste os processos com `vol -f victim.raw <FAMILIA>.pslist` e encontre `SearchIndexer.exe` pelo nome da imagem. Copie o PID decimal da linha desse processo, não o PPID.

Resposta: `2...`

### Tarefa 1, pergunta 4 - What is the last directory accessed by the user? (The last folder name as it is?)

Extraia ShellBags do registro com o plugin disponível. Se a versão atual do Volatility 3 não o tiver, use `volatility -f victim.raw --profile=<PERFIL> shellbags`. Ordene as entradas de diretório pelos horários de acesso exibidos, exclua arquivos individuais e copie o nome final da pasta mais recente.

Resposta: `del...`

### Tarefa 2, pergunta 1 - There are many suspicious open ports; which one is it? (ANSWER format: protocol:port)

Execute `vol -f victim.raw <FAMILIA>.netscan`. Correlacione as portas com os PIDs suspeitos e identifique a porta incomum aberta pelo processo malicioso. Envie o protocolo e a porta no formato `PROTOCOLO:porta`, não o endereço IP.

Resposta: `UDP...`

### Tarefa 2, pergunta 2 - Vads tag and execute protection are strong indicators of malicious processes; can you find which they are? (ANSWER format: Pid1;Pid2;Pid3)

Execute `vol -f victim.raw <FAMILIA>.malfind`. Agrupe as regiões VAD com proteção executável e tags suspeitas por PID, descarte processos sem evidência de injeção e anote os três PIDs na ordem pedida, separados por ponto e vírgula, sem espaços.

Resposta: `186...`

### Tarefa 3, pergunta 1 - 'www.go****.ru' (write full url without any quotation marks)

Faça dump dos processos suspeitos com `vol -f victim.raw <FAMILIA>.memmap --pid <PID> --dump`. Busque strings ASCII e UTF-16LE que combinem com `www.go` e `.ru`; confira o contexto do processo e envie o domínio completo, sem aspas.

Resposta: `www...`

### Tarefa 3, pergunta 2 - 'www.i****.com' (write full url without any quotation marks)

Nos mesmos dumps, filtre cadeias que começam por `www.i` e terminam em `.com`. Compare as ocorrências com os processos de `malfind` e selecione a que preenche o padrão de quatro caracteres mascarados na pergunta.

Resposta: `www...`

### Tarefa 3, pergunta 3 - 'www.ic******.com'

Continue a busca por ASCII e UTF-16LE, agora com o prefixo mais específico `www.ic`. Diferencie este domínio do anterior pela grafia completa e envie-o sem aspas ou barra final.

Resposta: `www...`

### Tarefa 3, pergunta 4 - 202.***.233.*** (Write full IP)

Procure nos dumps uma cadeia IPv4 que comece com `202.` e tenha `233` no terceiro octeto. Confirme a ocorrência em memória do processo malicioso, complete os octetos faltantes e envie só o IP.

Resposta: `202...`

### Tarefa 3, pergunta 5 - ***.200.**.164 (Write full IP)

Busque cadeias IPv4 cujo segundo octeto seja `200` e o último `164`. Compare as candidatas entre os dumps suspeitos e valide a combinação com o contexto de rede observado em `netscan`.

Resposta: `209...`

### Tarefa 3, pergunta 6 - 209.190.***.***

Filtre cadeias que comecem por `209.190.` nos mesmos dumps. Leia os dois octetos finais da ocorrência completa e confirme que a sequência aparece associada ao processo investigado.

Resposta: `209...`

### Tarefa 3, pergunta 7 - What is the unique environmental variable of PID 2464?

Execute `vol -f victim.raw <FAMILIA>.envars --pid 2464` e compare as variáveis com as de processos legítimos. A variável exclusiva do processo suspeito é o nome pedido; envie o nome da variável, não seu valor.

Resposta: `OAN...`

Confirme 100% e apague ZIP e dumps temporários após a análise.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

## Referência complementar

- [Análise de plugins de Volatility usados na sala](https://z3f1r0.github.io/posts/forensics/).
