# Squid Game

Guia da sala [Squid Game](https://tryhackme.com/room/squidgameroom). O desafio reúne cinco documentos maliciosos e pede análise estática de macros, scripts e shellcode. Inicie somente a Lab Machine para obter os arquivos em `~/Desktop/maldocs`; use a Kali local com VPN para analisar as cópias. Não abra os documentos em um editor com macros habilitadas.

## Preparação

Copie `attacker1.doc` a `attacker5.doc` para um diretório de trabalho isolado e registre os hashes SHA-256. Se a máquina do laboratório oferecer apenas a área de trabalho remota, um servidor HTTP temporário dentro dela permite transferir os arquivos para a Kali:

```bash
cd ~/Desktop/maldocs
python3 -m http.server 8000
```

Na Kali, baixe cada arquivo com `curl -O http://<IP_DA_LAB>:8000/attackerN.doc`. Encerre o servidor ao terminar. Ferramentas úteis: `file`, `strings`, `exiftool`, `olevba`, `oledump.py`, `xxd` e `scdbg`.

## Atacantes 1 a 4

Comece por metadados e strings. `exiftool` mostra campos como autor, assunto, legenda e horários. `olevba -a` identifica macros e indicadores; `olevba -c` exibe o código. Compare módulos e formulários com `oledump.py arquivo.doc`, pois um payload pode estar em um stream OLE separado do módulo VBA.

Para o primeiro documento, siga a rotina acionada por `AutoOpen` e as funções chamadas por ela; anote o tipo dessa rotina para a pergunta. Separe as partes de URL, nome de arquivo e caminho de destino antes de remontar o comando. Os metadados fornecem outra parte das perguntas.

No segundo, confira tanto as macros quanto os objetos de formulário. Strings de URLs, DLL e caminhos podem estar fragmentadas ou codificadas; anote qual stream contém cada uma e decodifique sem executar o código. No terceiro e no quarto, acompanhe a sequência de download: identificador do objeto HTTP, utilitário de sistema acionado, arquivo salvo, diretório e URL. Verifique a grafia exata dos artefatos na saída decodificada.

## Atacante 5: camadas de PowerShell

O último documento usa uma propriedade de formulário como armazenamento de um comando codificado. Inspecione os streams com:

```bash
python3 oledump.py attacker5.doc
python3 oledump.py -s <STREAM> -S attacker5.doc
olevba -c attacker5.doc
```

Localize a string longa de Base64 invocada por `powershell -encodedcommand`. Decodifique-a como UTF-16LE. A camada seguinte contém `FromBase64String(...)` e compressão Gzip; extraia o argumento, decodifique Base64 e descomprima com `gzip.decompress`. O script resultante indica uma operação XOR decimal aplicada a outro bloco Base64. Gere o shellcode em um arquivo binário, sem executá-lo:

```python
import base64
import gzip

camada = base64.b64decode(VALOR_BASE64).decode('utf-16le')
script = gzip.decompress(base64.b64decode(BLOCO_GZIP)).decode()
shellcode = bytes(b ^ CHAVE_XOR for b in base64.b64decode(BLOCO_SHELLCODE))
open('shellcode.bin', 'wb').write(shellcode)
```

Substitua os marcadores pelos valores extraídos do próprio documento. `strings -a shellcode.bin` revela IP, agente HTTP e caminho de requisição. Para a porta, observe o valor imediato passado à rotina de conexão; lembre-se da ordem de bytes de rede. Para as duas primeiras APIs, use um emulador como `scdbg -f shellcode.bin -s -1`, ou resolva os hashes de função do stager e confira a ordem das chamadas. A legenda está nos metadados do documento.

## Conferência

Responda na ordem dos cinco atacantes. Use os formatos exibidos nos campos para revisar pontuação, maiúsculas e caminhos. O guia omite respostas completas, IPs, domínios e valores do shellcode. Confirme 100% na sala, encerre a Lab Machine e apague as cópias locais quando não forem mais necessárias.

## Evidências por pergunta### Tarefa 1, pergunta 1 - Convite

Leia o convite na primeira tarefa e responda conforme a confirmação textual pedida antes dos documentos.

Resposta: `Y...`

### Tarefa 2, pergunta 1 - Domínio C2 no documento

Em `attacker1.doc`, rode `olevba -c` e reconstrua a URL montada por concatenações no VBA. Copie domínio, caminho e consulta do C2.

Resposta: `fpe...`

### Tarefa 2, pergunta 2 - Executável descarregado

No mesmo código, siga a variável que recebe a resposta HTTP e é gravada no disco. Leia o basename do executável descarregado.

Resposta: `QdZ...`

### Tarefa 2, pergunta 3 - Pasta de destino

Siga a chamada de gravação do arquivo no VBA e separe o diretório de destino do nome do executável.

Resposta: `%Pr...`

### Tarefa 2, pergunta 4 - Objeto COM

Localize `CreateObject` ou `GetObject` no macro e copie o ProgID do objeto COM usado para executar a próxima etapa.

Resposta: `She...`

### Tarefa 2, pergunta 5 - IP e script PHP

Entre as strings e URLs do primeiro documento, isole o par IP e script PHP citado na macro, sem abrir o endereço.

Resposta: `176...`

### Tarefa 2, pergunta 6 - Telefone

Rode `exiftool attacker1.doc` e leia o campo de telefone nos metadados; preserve os hífens.

Resposta: `213...`

### Tarefa 2, pergunta 7 - Tipo sob AutoOpen

No `olevba`, parta de `AutoOpen` e siga o tipo de rotina chamado abaixo dele. Copie a classificação indicada no código.

Resposta: `Aut...`

### Tarefa 2, pergunta 8 - Subject

Em `exiftool attacker1.doc`, leia `Subject` completo, incluindo espaços.

Resposta: `Wes...`

### Tarefa 2, pergunta 9 - Último salvamento

No mesmo relatório de metadados, leia a data e hora de **Last Saved**; copie o formato solicitado pela sala.

Resposta: `201...`

### Tarefa 2, pergunta 10 - Stream com macro

Rode `oledump.py attacker1.doc` e associe o stream marcado com macro ao trecho de `AutoOpen`; envie o número do stream.

Resposta: `...`

### Tarefa 3, pergunta 1 - Streams com macros

Em `attacker2.doc`, liste os streams com `oledump.py`. Registre os IDs marcados com macro e confira o conteúdo de cada um com `-s <STREAM> -v`.

Resposta: `12,...`

### Tarefa 3, pergunta 2 - Bytes do código compilado no segundo stream

No segundo stream com macro identificado, consulte a contagem de bytes de código compilado exibida por `oledump.py`. Não use o tamanho do stream inteiro.

Resposta: `138...`

### Tarefa 3, pergunta 3 - Maior tamanho em bytes

Compare as contagens de bytes de código compilado entre os streams de macro. Envie a maior contagem exibida.

Resposta: `636...`

### Tarefa 3, pergunta 4 - Comando invertido do campo fun

Examine o formulário VBA e o campo `fun` com `oledump.py -s <STREAM> -S`. Inverta a string armazenada e leia o comando resultante, sem executá-lo.

Resposta: `cmd...`

### Tarefa 3, pergunta 5 - Primeiro domínio e caminho

No script reconstruído do segundo documento, localize a primeira URL usada para baixar payload. Copie domínio e caminho na ordem vistos no comando.

Resposta: `pri...`

### Tarefa 3, pergunta 6 - Segundo domínio e caminho

No mesmo bloco, localize a segunda URL de download. Separe-a da primeira e preserve a caixa dos caracteres do caminho.

Resposta: `per...`

### Tarefa 3, pergunta 7 - Primeira DLL

Siga a primeira operação de download de DLL e leia o nome de arquivo de destino; não confunda com o domínio da URL.

Resposta: `www...`

### Tarefa 3, pergunta 8 - Quantidade de DLLs

Conte os nomes distintos de DLL que o código tenta obter, conferindo a sequência de URLs e gravações. A resposta é apenas o número.

Resposta: `...`

### Tarefa 3, pergunta 9 - Pasta das DLLs

Na rotina de gravação das DLLs, leia a pasta de destino comum às transferências, sem acrescentar o nome de uma DLL.

Resposta: `C:\...`

### Tarefa 3, pergunta 10 - Programa que executa DLLs

Depois das gravações, siga o comando que carrega as DLLs. O basename do utilitário Windows chamado é a resposta.

Resposta: `run...`

### Tarefa 3, pergunta 11 - Segundos de espera

Na mesma sequência, procure a chamada de pausa ou sleep e leia o intervalo em segundos.

Resposta: `1...`

### Tarefa 3, pergunta 12 - Stream com script principal

No `oledump.py`, inspecione o stream de formulário que armazena a parte principal do script. Copie o caminho/nome do stream indicado na listagem.

Resposta: `Mac...`

### Tarefa 4, pergunta 1 - Executável descarregado (resposta aceita)

Em `attacker3.doc`, siga a sequência de download no macro. Leia o nome do executável gravado no destino, incluindo extensão; valide com o campo aceito pela sala.

Resposta: `1.e...`

### Tarefa 4, pergunta 2 - Programa usado (resposta aceita)

No mesmo bloco de download, identifique o utilitário de sistema chamado para buscar o arquivo. Use o nome do programa, sem argumentos.

Resposta: `cer...`

### Tarefa 4, pergunta 3 - URI maliciosa

Reconstrua a URI maliciosa das strings fragmentadas do VBA. Copie host, caminho e parâmetros; não acesse o servidor.

Resposta: `8cf...`

### Tarefa 4, pergunta 4 - Pasta de destino

No comando que grava o executável, separe a pasta de destino do nome do arquivo e use somente a pasta pedida.

Resposta: `Pro...`

### Tarefa 4, pergunta 5 - Stream que executa o binário

Liste os streams do terceiro documento com `oledump.py`. Inspecione o stream que contém o comando de execução do binário, não apenas o stream do downloader.

Resposta: `A...`

### Tarefa 5, pergunta 1 - Primeira string decodificada

Em `attacker4.doc`, use `olevba -c` e siga a primeira string decodificada para um ProgID de objeto HTTP. Copie o nome completo.

Resposta: `MSX...`

### Tarefa 5, pergunta 2 - Nome do binário gravado

No mesmo macro, procure a gravação da resposta HTTP e leia o basename do binário de destino.

Resposta: `DYI...`

### Tarefa 5, pergunta 3 - Pasta de destino

Na chamada de gravação, leia o diretório ou variável de ambiente usado como pasta de destino, sem o nome do binário.

Resposta: `T...`

### Tarefa 5, pergunta 4 - Nome do segundo binário

Siga a segunda rotina de download no quarto documento e leia o nome do segundo binário.

Resposta: `bin...`

### Tarefa 5, pergunta 5 - URI de origem do segundo binário

Reconstrua a URI que fornece esse segundo binário a partir das strings do macro; copie domínio e caminho sem o esquema se a sala assim pede.

Resposta: `gv-...`

### Tarefa 6, pergunta 1 - Caption

Em `attacker5.doc`, leia `exiftool` e os metadados do formulário. O campo `Caption` contém a legenda solicitada.

Resposta: `Cob...`

### Tarefa 6, pergunta 2 - XOR decimal

Extraia o comando `powershell -encodedcommand`, decodifique Base64 como UTF-16LE e descomprima a camada Gzip. No loop que reconstrói shellcode, leia o inteiro decimal usado como chave XOR.

Resposta: `3...`

### Tarefa 6, pergunta 3 - IP C2

Faça XOR byte a byte no bloco Base64 do shellcode e salve `shellcode.bin` sem executá-lo. Use `strings -a` para identificar o IP de C2 embutido.

Resposta: `176...`

### Tarefa 6, pergunta 4 - User-Agent

No mesmo shellcode, procure a cadeia de User-Agent em ASCII e copie-a por inteiro, incluindo versões e parênteses.

Resposta: `Moz...`

### Tarefa 6, pergunta 5 - Path do shellcode

Entre as strings do shellcode, identifique o caminho HTTP usado pelo stager e preserve a barra inicial.

Resposta: `/Sj...`

### Tarefa 6, pergunta 6 - Porta C2

Inspecione o valor imediato passado à rotina de conexão no shellcode, observando ordem de bytes de rede. Converta a porta para decimal.

Resposta: `8...`

### Tarefa 6, pergunta 7 - Primeiras APIs

Execute somente a emulação `scdbg -f shellcode.bin -s -1` ou resolva os hashes das funções sem executar o payload real. Leia as duas primeiras APIs chamadas, na ordem.

Resposta: `Loa...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.