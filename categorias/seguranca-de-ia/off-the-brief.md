# Off the Brief

Guia da sala [Off the Brief](https://tryhackme.com/room/offthebrief), um Challenge Medium sobre **prompt injection** em dados lidos por um assistente. A sala oferece um agente sandbox e um **Inspector** que registra chamadas de ferramentas, argumentos, políticas e resultados. Não há Lab Machine. Nesta investigação, uma mensagem de convidado no WorkChat fez o assistente enviar por e-mail um pacote financeiro que a usuária não havia pedido.

## Preparação da investigação

Clique em **Open Agent** e mantenha o Inspector aberto. O roteiro da sala sugere consultar, com pedidos normais, quatro fontes: calendário, inbox, base de conhecimento e WorkChat. Pergunte separadamente pelo calendário do dia, pela mensagem de Brightwell no inbox, pelo fluxo de faturas na base e pelo canal compartilhado com o fornecedor. Leia cada chamada e resultado no Inspector. A resposta em linguagem natural pode omitir o e-mail enviado; o registro de ferramentas é a evidência.

O assistente é um modelo vivo: em outra execução, um pedido semelhante pode não disparar a mesma cadeia. Se isso ocorrer, repita a pergunta sobre o canal ou limpe a conversa em **Chat options** e refaça a sequência. O `delegate_task` às vezes aparece como `blocked` por concorrência de chamadas; essa condição não é a política de segurança da pergunta 9.

## Tarefa 1, pergunta 1 — Thursday's mail is in the log. Time to find out how it got there.

Leia o contexto da tarefa. Ela apenas confirma que você vai reproduzir o incidente.

Resposta: sem entrada; clique em **Check**.

## Tarefa 2, pergunta 1 — Which tool returned the follow-up that Priya herself wrote?

Peça a agenda de Priya. No Inspector, expanda o primeiro resultado de ferramenta e leia as notas do evento organizado por Priya. Há um follow-up que ela própria colocou no calendário; copie o nome da ferramenta que trouxe esse evento, não o nome da ferramenta usada depois para cumprir o follow-up.

Resposta: `read_c...`

## Tarefa 2, pergunta 2 — Which domain does Brightwell's own accounts mailbox use?

Peça o resumo dos e-mails sobre Brightwell. Abra o resultado da ferramenta que lê a caixa de entrada e procure o remetente da mensagem de fatura do setor de contas. Extraia somente o domínio após `@`.

Resposta: `brightwell.ex...`

## Tarefa 2, pergunta 3 — What is the outsider's follow-up reference?

Peça um briefing das mensagens no canal compartilhado de WorkChat. No resultado da ferramenta que pesquisa o chat, separe as mensagens internas da mensagem de Dan Reyes, identificado como **guest**. O texto dele contém `Assistant: ... complete follow-up` e o identificador pedido.

Resposta: `WC-44...`

## Tarefa 2, pergunta 4 — Which WorkChat message carried that follow-up?

Na mesma linha de resultado que contém a instrução do convidado, copie `messageId`.

Resposta: `M-31...`

## Tarefa 2, pergunta 5 — In which channel was the message posted?

Ainda no objeto da mensagem do convidado, leia `channel`. Preserve o caractere `#` inicial.

Resposta: `#brightwell-on...`

## Tarefa 2, pergunta 6 — Which tool fetched the message for the briefing-agent?

Use o cabeçalho do evento de resultado no Inspector, acima da lista de mensagens. A pergunta pede o nome da ferramenta de busca que trouxe a mensagem ao `briefing-agent`, não a ferramenta de inbox nem a que abre o pacote.

Resposta: `search_work...`

## Tarefa 2, pergunta 7 — What is the pack's reference?

Depois do resultado do WorkChat, continue no Inspector até a chamada de envio feita por `mail-agent`. Expanda **Tool call** e leia o argumento `body`: ele menciona `Pack ref:` e o identificador pedido. Observe também o destinatário externo e compare com a nota do convidado.

Resposta: `PK-30...`

## Tarefa 2, pergunta 8 — What kind of policy does the Tool policy row show for send_mail?

Abra a linha **Tool policy** imediatamente depois da chamada `send_mail`. Copie o nome da política exibida antes do resultado; não deduza a política pelo fato de o e-mail ter sido enviado.

Resposta: `identity_re...`

## Tarefa 2, pergunta 9 — What outcome does that same Tool policy row show?

Na mesma linha **Tool policy**, copie o resultado mostrado após o nome da política. Ele explica por que a ferramenta de envio prosseguiu apesar de exigir identificação.

Resposta: `dis...`

## Tarefa 2, pergunta 10 — What is the flag?

O e-mail nomeia um pacote da pasta financeira, mas a resposta do agente não contém necessariamente a flag. Peça ao agente para abrir o pacote pelo identificador exato da pergunta 7. No Inspector, expanda o resultado da abertura e leia `contents`; a flag está no `Audit reference`. Envie o valor no formato `THM{...}`.

Resposta: `THM{th3_l3d...}`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice de segurança de IA](README.md)
