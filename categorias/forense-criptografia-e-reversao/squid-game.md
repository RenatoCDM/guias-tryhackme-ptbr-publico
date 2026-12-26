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

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Convite | `Y...` |
| 2 | 1 | Domínio C2 no documento | `fpe...` |
| 2 | 2 | Executável descarregado | `QdZ...` |
| 2 | 3 | Pasta de destino | `%Pr...` |
| 2 | 4 | Objeto COM | `She...` |
| 2 | 5 | IP e script PHP | `176...` |
| 2 | 6 | Telefone | `213...` |
| 2 | 7 | Tipo sob AutoOpen | `Aut...` |
| 2 | 8 | Subject | `Wes...` |
| 2 | 9 | Último salvamento | `201...` |
| 2 | 10 | Stream com macro | `...` |
| 3 | 1 | Streams com macros | `12,...` |
| 3 | 2 | Bytes do código compilado no segundo stream | `138...` |
| 3 | 3 | Maior tamanho em bytes | `636...` |
| 3 | 4 | Comando invertido do campo fun | `cmd...` |
| 3 | 5 | Primeiro domínio e caminho | `pri...` |
| 3 | 6 | Segundo domínio e caminho | `per...` |
| 3 | 7 | Primeira DLL | `www...` |
| 3 | 8 | Quantidade de DLLs | `...` |
| 3 | 9 | Pasta das DLLs | `C:\...` |
| 3 | 10 | Programa que executa DLLs | `run...` |
| 3 | 11 | Segundos de espera | `...` |
| 3 | 12 | Stream com script principal | `Mac...` |
| 4 | 1 | Executável descarregado (resposta aceita) | `1.e...` |
| 4 | 2 | Programa usado (resposta aceita) | `cer...` |
| 4 | 3 | URI maliciosa | `8cf...` |
| 4 | 4 | Pasta de destino | `Pro...` |
| 4 | 5 | Stream que executa o binário | `...` |
| 5 | 1 | Primeira string decodificada | `MSX...` |
| 5 | 2 | Nome do binário gravado | `DYI...` |
| 5 | 3 | Pasta de destino | `TE...` |
| 5 | 4 | Nome do segundo binário | `bin...` |
| 5 | 5 | URI de origem do segundo binário | `gv-...` |
| 6 | 1 | Caption | `Cob...` |
| 6 | 2 | XOR decimal | `...` |
| 6 | 3 | IP C2 | `176...` |
| 6 | 4 | User-Agent | `Moz...` |
| 6 | 5 | Path do shellcode | `/Sj...` |
| 6 | 6 | Porta C2 | `80...` |
| 6 | 7 | Primeiras APIs | `Loa...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
