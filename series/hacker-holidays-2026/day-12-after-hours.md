# Dia 12 - After Hours

Guia da sala [After Hours](https://tryhackme.com/room/hh-afterhours-b090d1f0). O anexo contém um repositório WMI do Windows; uma classe personalizada guarda um executável .NET comprimido que contém a flag codificada.

## 1. Identificar o repositório WMI

Baixe **Task Files** pela sala e extraia o ZIP na Kali local. Os arquivos `OBJECTS.DATA`, `INDEX.BTR` e `MAPPING*.MAP` pertencem ao repositório CIM/WMI. Procure nomes de classes e campos em `OBJECTS.DATA`:

```bash
unzip attachments.zip -d after-hours
cd after-hours
strings -a OBJECTS.DATA | grep -E 'EventFilter|CommandLineEventConsumer|HardwareTelemetry|ConfigData' | head
```

A persistência não aparece nas chaves Run nem em tarefas agendadas: há uma assinatura de evento WMI. A classe `Win32_HardwareTelemetry` e a propriedade `ConfigData` apontam para o conteúdo embutido.

## 2. Recuperar o payload sem executá-lo

O valor de `ConfigData` contém uma sequência Base64 que começa com `7VZPbFRFGP`. Ela representa um fluxo **DEFLATE bruto** (`wbits=-15`). Extraia e descomprima com Python:

```python
import base64
import re
import zlib
from pathlib import Path

data = Path('OBJECTS.DATA').read_bytes()
for candidate in re.findall(rb'7VZPbFRFGP[A-Za-z0-9+/]+={0,2}', data):
    try:
        payload = zlib.decompress(base64.b64decode(candidate), -15)
    except (ValueError, zlib.error):
        continue
    if payload.startswith(b'MZ'):
        Path('payload.exe').write_bytes(payload)
        print(len(payload), 'bytes')
        break
```

No teste, o arquivo resultante era um executável .NET de 4096 bytes. Faça análise estática das strings Unicode, sem rodá-lo:

```bash
strings -el payload.exe | grep -E -C2 'net user|cmd.exe|bytelotus'
```

O comando embutido `net user` contém uma cadeia Base64 como senha. Decodifique apenas esse argumento com `base64.b64decode(...).decode()`; o resultado é a flag. Envie-a e confirme 100% na sala.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the flag? | `THM{P4t...}` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice Hacker Holidays 2026](README.md)
