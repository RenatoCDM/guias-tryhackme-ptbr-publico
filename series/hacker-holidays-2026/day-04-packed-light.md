# Dia 4 - Packed Light

Guia da sala [Packed Light](https://tryhackme.com/room/hh-packedlight-02e5330c). A captura de rede registra um programa que envia teclas digitadas em requisições HTTP periódicas. Cada caractere passa por XOR e Base64 antes de ser colocado em um cookie. Não há Lab Machine.

## 1. Inspecionar a captura

Baixe **Download Task Files** e extraia `traffic.pcapng`. Na Kali, use o Tshark para localizar as conversas e as requisições ao serviço na porta 8080:

```bash
tshark -r traffic.pcapng -q -z conv,ip
tshark -r traffic.pcapng -Y http.request \
  -T fields -e frame.number -e tcp.stream -e http.host -e http.request.uri \
  | head -30
```

Uma requisição a `/temp/updates.py` aparece antes das chamadas repetidas à raiz do site. Anote o número do fluxo TCP e leia seu conteúdo:

```bash
tshark -r traffic.pcapng -q -z follow,tcp,ascii,NUMERO_DO_FLUXO
```

O corpo da resposta contém um script Python. Ele mostra como o programa registra teclas, constrói a chave de XOR a partir de duas partes e coloca o resultado Base64 no cookie `hotel_sess_state`. A função processa **um caractere por chamada**, reiniciando a posição da chave em cada requisição.

## 2. Reconstituir os caracteres

Filtre as requisições enviadas pelo cliente do script, preservando a ordem da captura:

```bash
tshark -r traffic.pcapng \
  -Y 'http.user_agent contains "ByteLotusClient"' \
  -T fields -e http.cookie > cookies.txt
head cookies.txt
```

Substitua as duas partes da chave pelos valores lidos em `getkey()` de `updates.py` e decodifique cada cookie separadamente:

```python
import base64

key = ("PARTE_1" + "PARTE_2").encode()
result = []
for line in open("cookies.txt"):
    encoded = line.strip().split("=", 1)[1]
    encrypted = base64.b64decode(encoded)
    raw = bytes(byte ^ key[i % len(key)] for i, byte in enumerate(encrypted))
    result.append(raw.decode("utf-8"))
print("".join(result))
```

O texto reconstruído contém a flag. Envie-a na pergunta da sala e confirme a conclusão.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the flag? | `THM{V3r...}` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice Hacker Holidays 2026](README.md)
