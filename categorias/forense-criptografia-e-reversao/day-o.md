# Day-O

- Sala: [TryHackMe - Day-O](https://tryhackme.com/room/dayo)
- Categoria: forense, criptografia e engenharia reversa
- Técnicas: Volatility 3, análise de VAD, arquivos em memória, emulação de shellcode, PowerShell codificado e AES-256-CBC.

## Preparação

Inicie somente a **Lab Machine**. O dump `~/Desktop/artifacts/memory.mem` tem aproximadamente 4,1 GB; faça a análise no terminal da própria máquina para não transferir o arquivo inteiro. As ferramentas `vol` e `speakeasy` já vêm instaladas. A Kali local pode receber apenas os pequenos arquivos extraídos, caso prefira usá-la para a etapa final.

```bash
cd ~/Desktop/artifacts
vol -f memory.mem windows.pslist > /tmp/dayo-pslist.txt
vol -f memory.mem windows.malfind > /tmp/dayo-malfind.txt
```

Procure em `dayo-malfind.txt` uma região privada `PAGE_EXECUTE_READWRITE` com instruções, e anote o PID e o endereço inicial. Nesta captura, o processo suspeito tem PID `6260`. Use esse PID nas consultas seguintes; caso a captura da sala mude, substitua-o pelo encontrado na sua análise.

## Tarefa 1, pergunta 1 - Which executable contains the suspicious payload?

Cruze o PID da linha suspeita em `windows.malfind` com `windows.pslist` e com a linha de comando do processo:

```bash
vol -f memory.mem windows.cmdline --pid 6260
```

`pslist` abrevia o nome no campo de largura fixa, enquanto `cmdline` mostra o caminho completo. Informe apenas o nome do executável, sem o diretório.

Resposta: `Rev...`

## Tarefa 1, pergunta 2 - What is the starting virtual address of its private executable memory region?

Na saída de `windows.malfind`, leia a coluna **Start VPN** da região privada executável do processo. Ela aparece com as propriedades `VadS`, `PAGE_EXECUTE_READWRITE`, `PrivateMemory=1` e com um prólogo de função no hexdump. Informe o endereço hexadecimal, com o prefixo `0x`.

Resposta: `0x8...`

## Tarefa 1, pergunta 3 - Which file associated with the process also contains the same payload?

Liste os handles de arquivo do processo e identifique a imagem relacionada à revisão:

```bash
vol -f memory.mem windows.handles --pid 6260 | grep -E 'review-(cover|cache)'
```

Anote o endereço do objeto `File` da imagem na primeira coluna. Extraia o conteúdo com `windows.dumpfiles`, substituindo `<OBJETO_DA_IMAGEM>` pelo endereço encontrado:

```bash
mkdir -p /tmp/dayo-files /tmp/dayo-vad
vol -f memory.mem -o /tmp/dayo-files windows.dumpfiles --virtaddr <OBJETO_DA_IMAGEM>
vol -f memory.mem -o /tmp/dayo-vad windows.malfind --pid 6260 --dump
```

Compare os bytes iniciais do VAD extraído com o PNG. Eles reaparecem depois do marcador `IEND`, que fecha o conteúdo normal da imagem:

```python
from pathlib import Path
png = Path('<CAMINHO_DO_DUMP_PNG>').read_bytes()
vad = Path('<CAMINHO_DO_DUMP_VAD>').read_bytes()
print('Fim do PNG:', png.find(b'IEND') + 8)
print('Início do payload na imagem:', png.find(vad[:64]))
```

O nome da imagem associada ao processo é a resposta.

Resposta: `rev...`

## Tarefa 1, pergunta 4 - Which MITRE ATT&CK sub-technique best describes how the payload is stored in the recovered PNG file?

O código foi **embutido após o fim da estrutura PNG**, preservando os dados de imagem e usando o arquivo como portador do payload. Relacione essa forma de ocultação com a subtécnica de payload embutido em arquivo do MITRE ATT&CK, em vez de classificar apenas a execução posterior do código.

Resposta: `T10...`

## Tarefa 1, pergunta 5 - Which Windows API does the payload call to launch its next stage?

Emule, sem executar no sistema hospedeiro, o VAD despejado por `malfind`. O código é x86 bruto; `-r` e `-a x86` informam isso ao Speakeasy:

```bash
speakeasy -r -a x86 -t <CAMINHO_DO_DUMP_VAD> -o /tmp/dayo-speakeasy.json
```

O registro da emulação e a lista `entry_points[].apis[]` do JSON mostram a chamada de API que inicia `powershell.exe -NoProfile -EncodedCommand ...`.

Resposta: `ker...`

## Tarefa 1, pergunta 6 - What encryption key does the decoded stage use to decrypt the document cache?

No argumento da API, extraia a string após `-EncodedCommand` e decodifique-a como Base64 seguido de UTF-16LE. O PowerShell resultante usa `FromBase64String(...)` para montar a chave de 32 bytes, configura `AES` em modo `CBC`, usa os primeiros 16 bytes de `review-cache.dat` como IV e aplica `PKCS7`. Converta a chave decodificada em hexadecimal antes de responder. O [auxiliar de recuperação](scripts/day_o_recover.py) faz essa leitura a partir do JSON do Speakeasy, sem ter a chave gravada nele:

```bash
python3 scripts/day_o_recover.py /tmp/dayo-speakeasy.json <CAMINHO_DO_DUMP_CACHE>
```

Resposta: `7d7...`

## Tarefa 1, pergunta 7 - What is the flag?

No resultado de `windows.handles`, localize o objeto `File` de `review-cache.dat` e extraia o arquivo com `windows.dumpfiles --virtaddr <OBJETO_DO_CACHE>`, como na pergunta 3. Use o dump **DataSectionObject** da saída. O Volatility o alinha a uma página; portanto, os zeros finais podem não pertencer ao arquivo original.

Passe o JSON do Speakeasy e esse dump para `day_o_recover.py`. O auxiliar testa o comprimento cifrado compatível com AES, usa OpenSSL para decriptar o ZIP e lê `release/approval.txt` em memória. Confira que o ZIP contém também `release/contacts.csv`; a referência de aprovação no texto é a flag da sala.

Resposta: `THM{2b3...}`

## Arquivos auxiliares

- [day_o_recover.py](scripts/day_o_recover.py): extrai do relatório Speakeasy a etapa PowerShell e a chave AES, decripta o cache recuperado da memória e lê a flag no ZIP sem executar o malware.
