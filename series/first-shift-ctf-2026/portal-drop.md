# Portal Drop

Guia da sala [Portal Drop](https://tryhackme.com/room/portaldrop). A investigação usa o log HTTP do CRM e a árvore de processos do TryDetectMe XDR.

## 1. Delimitar o ataque nos logs

Baixe **Download Task Files**. Na Kali, conte os códigos de resposta dos pedidos de login em **todo** o arquivo, pois a pergunta pede os totais gerais, não apenas os pedidos do IP atacante:

```bash
grep 'POST /CRM/login.php HTTP/1.1" 200' access-combined-crm*.log | wc -l
grep 'POST /CRM/login.php HTTP/1.1" 401' access-combined-crm*.log | wc -l
```

Encontre o endereço que concentra recusas e, mais tarde, obtém sucesso. Filtre suas ações após o login:

```bash
grep '^IP_SUSPEITO ' access-combined-crm*.log | grep -E 'login.php|upload.php|uploads/'
```

Os pedidos de `upload.php` e do PHP em `uploads/` mostram o agente HTTP, o nome do arquivo e o horário da primeira execução. O parâmetro `q` é Base64 aplicado duas vezes. Decodifique cada camada, acrescentando preenchimento `=` se necessário:

```python
import base64

value = "VALOR_DE_Q"
for _ in range(2):
    value = base64.b64decode(value + "=" * (-len(value) % 4)).decode()
    print(value)
```

O primeiro pedido recupera um comando de reconhecimento; o segundo revela uma conexão reversa com `/dev/tcp/`.

## 2. Correlacionar com o EDR

Abra o **EDR Console** vinculado pela sala. No alerta **Suspicious File Write**, leia o caminho do PHP em **IOC/Indicators** e a técnica de persistência **Server Software Component: Web Shell**. No alerta **Shell Spawn**, expanda **Process Info** até o `bash` filho e consulte os indicadores de rede. Em **System Discovery**, percorra os processos `cat` e `curl`: o primeiro mostra a leitura de uma configuração sensível, e o segundo revela o destino da transferência do banco de dados.

## 3. Responder aos alertas

Em **Actions/Response**, escolha as ações que correspondem à evidência de cada alerta:

| Alerta | Ações confirmadas |
| --- | --- |
| Suspicious File Write | Coletar e colocar `<ARQUIVO_PHP_SINALIZADO>` em quarentena; analisar a causa raiz |
| Shell Spawn | Encerrar o processo `bash`; bloquear o IPv4 sinalizado |
| System Discovery | Bloquear domínio/IP sinalizado; isolar o host para DFIR; analisar a causa raiz |
| Hands-On-Keyboard Root Activity | Contatar o usuário; revisar mudanças no Nginx; fechar como falso positivo se as ações forem aprovadas |

O último alerta pertence a outro host e tem baixa confiança. Depois que o EDR confirmar todas as ações, copie a flag exibida e envie-a na pergunta final da sala.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What is the IP address that initiated the brute force on the CRM web portal? | `34....` |
| 1 | 2 | How many successful and failed logins are seen in the logs? | `18,...` |
| 1 | 3 | Following the brute force, which user-agent was used for the file upload? | `pyt...` |
| 1 | 4 | What was the name of the suspicious file uploaded by the attacker? | `inv...` |
| 1 | 5 | At what time did the attacker first invoke the uploaded script? | `202...` |
| 1 | 6 | What is the first decoded command the attacker ran on the CRM? | `who...` |
| 1 | 7 | Based on the attacker’s activity on the CRM, which MITRE ATT&CK Persistence sub-technique ID is most applicable? | `T15...` |
| 1 | 8 | Which process image executes attacker commands received from the web? | `/us...` |
| 1 | 9 | What command allowed the attacker to open a bash reverse shell? | `bas...` |
| 1 | 10 | Which Linux user executes the entered malicious commands? | `www...` |
| 1 | 11 | What sensitive CRM configuration file did the attacker access? | `/et...` |
| 1 | 12 | Which domain was used to exfiltrate the CRM portal database? | `por...` |
| 1 | 13 | What flag do you get after completing all 12 EDR response actions? | `THM{p0r...}` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
