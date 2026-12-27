# Portal Drop

Guia da sala [Portal Drop](https://tryhackme.com/room/portaldrop). A investigação usa o log HTTP do CRM e a árvore de processos do TryDetectMe XDR.

## Preparação: delimitar o ataque nos logs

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

### Correlacionar com o EDR

Abra o **EDR Console** vinculado pela sala. No alerta **Suspicious File Write**, leia o caminho do PHP em **IOC/Indicators** e a técnica de persistência **Server Software Component: Web Shell**. No alerta **Shell Spawn**, expanda **Process Info** até o `bash` filho e consulte os indicadores de rede. Em **System Discovery**, percorra os processos `cat` e `curl`: o primeiro mostra a leitura de uma configuração sensível, e o segundo revela o destino da transferência do banco de dados.

### Responder aos alertas

Em **Actions/Response**, escolha as ações que correspondem à evidência de cada alerta:

| Alerta | Ações confirmadas |
| --- | --- |
| Suspicious File Write | Coletar e colocar `<ARQUIVO_PHP_SINALIZADO>` em quarentena; analisar a causa raiz |
| Shell Spawn | Encerrar o processo `bash`; bloquear o IPv4 sinalizado |
| System Discovery | Bloquear domínio/IP sinalizado; isolar o host para DFIR; analisar a causa raiz |
| Hands-On-Keyboard Root Activity | Contatar o usuário; revisar mudanças no Nginx; fechar como falso positivo se as ações forem aprovadas |

O último alerta pertence a outro host e tem baixa confiança. Confirme as ações correspondentes à evidência antes de copiar a flag final.

## Tarefa 1, pergunta 1 - What is the IP address that initiated the brute force on the CRM web portal?

No `access-combined-crm*.log`, filtre os `POST /CRM/login.php` com resposta `401` e agrupe pelo primeiro campo (IP). O endereço que concentra falhas e depois obtém `200` é o atacante.

Resposta: `34....`

## Tarefa 1, pergunta 2 - How many successful and failed logins are seen in the logs?

Execute as duas contagens de `POST /CRM/login.php` mostradas na preparação **em todo o log**, uma para `200` e outra para `401`. Informe os totais na ordem pedida pela sala.

Resposta: `18,...`

## Tarefa 1, pergunta 3 - Following the brute force, which user-agent was used for the file upload?

Filtre o IP da pergunta 1 depois do login bem-sucedido e localize o pedido a `upload.php`. Leia o valor literal de `User-Agent` nessa linha do log.

Resposta: `pyt...`

## Tarefa 1, pergunta 4 - What was the name of the suspicious file uploaded by the attacker?

No alerta **Suspicious File Write** do EDR, expanda **IOC/Indicators** e leia o nome do PHP escrito em `uploads/`. Confira esse nome nos pedidos HTTP posteriores do mesmo IP.

Resposta: `inv...`

## Tarefa 1, pergunta 5 - At what time did the attacker first invoke the uploaded script?

No log HTTP, filtre o caminho `uploads/<ARQUIVO_DA_PERGUNTA_4>` e ordene por horário. Copie o timestamp da primeira requisição que executou o script.

Resposta: `202...`

## Tarefa 1, pergunta 6 - What is the first decoded command the attacker ran on the CRM?

Extraia o parâmetro `q` da primeira requisição ao PHP enviado. Aplique duas decodificações Base64 com o trecho Python da preparação; o primeiro texto legível é o comando pedido.

Resposta: `who...`

## Tarefa 1, pergunta 7 - Based on the attacker’s activity on the CRM, which MITRE ATT&CK Persistence sub-technique ID is most applicable?

No alerta **Suspicious File Write**, leia a técnica de persistência associada ao PHP em `uploads/`. Na página ATT&CK de **Server Software Component: Web Shell**, copie o identificador da subtécnica.

Resposta: `T15...`

## Tarefa 1, pergunta 8 - Which process image executes attacker commands received from the web?

No alerta **Shell Spawn**, expanda **Process Info** e siga a árvore até o processo filho que interpreta os comandos enviados pelo PHP. Copie o caminho completo de `Image` desse processo.

Resposta: `/us...`

## Tarefa 1, pergunta 9 - What command allowed the attacker to open a bash reverse shell?

Decodifique duas vezes o `q` da requisição seguinte à primeira execução. A linha com `/dev/tcp/` é o comando de shell reversa; transcreva-o integralmente.

Resposta: `bas...`

## Tarefa 1, pergunta 10 - Which Linux user executes the entered malicious commands?

No alerta **Shell Spawn**, leia o usuário efetivo do processo filho da aplicação web. Confirme-o na árvore de processos que executa os comandos recebidos.

Resposta: `www...`

## Tarefa 1, pergunta 11 - What sensitive CRM configuration file did the attacker access?

No alerta **System Discovery**, selecione o processo `cat` da árvore do atacante e leia seu argumento de arquivo. Copie o caminho completo da configuração acessada.

Resposta: `/et...`

## Tarefa 1, pergunta 12 - Which domain was used to exfiltrate the CRM portal database?

Ainda em **System Discovery**, abra o processo `curl` relacionado ao banco e leia o host da URL de destino. Responda com o domínio, sem caminho de URL.

Resposta: `por...`

## Tarefa 1, pergunta 13 - What flag do you get after completing all 12 EDR response actions?

Em **Actions/Response**, aplique as ações da tabela da preparação aos quatro alertas e confirme todas as 12 respostas no EDR. A interface exibe a flag quando a última ação correta é aceita.

Resposta: `THM{p0r...}`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice First Shift](README.md)
