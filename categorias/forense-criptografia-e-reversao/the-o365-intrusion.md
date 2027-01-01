# The O365 Intrusion

Guia da sala [The O365 Intrusion](https://tryhackme.com/room/theo365intrusion). A investigação reconstrói acesso indevido ao Microsoft 365 a partir de logs no Splunk. Inicie apenas a **Lab Machine**, abra o endereço do Splunk exibido na tarefa e selecione **All time**. O índice da sala é `vantage`. A AttackBox não é necessária.

Os eventos relevantes estão nos sourcetypes `o365:graph:api`, `o365:management:activity` e `o365:reporting:messagetrace`. Compare horários no mesmo fuso mostrado pelo Splunk antes de calcular intervalos. Ao terminar, encerre a Lab Machine.

## Tarefa 1, pergunta 1 - I have reviewed the active case briefing and I am ready to begin.

Leia o briefing do caso e confirme que está pronto para investigar. Esta pergunta não pede texto.

Resposta: sem entrada; clique em **Check**.

## Tarefa 2, pergunta 1 - What is the first timestamp at which a non-macOS device signed into Marcus Webb's account? (Format: YYYY-MM-DD HH:MM:SS)

Liste os logins da Graph API de Marcus com `_time`, `deviceDetail.operatingSystem` e `ipAddress`. Ordene por horário, identifique o primeiro registro cujo sistema não é macOS e copie o timestamp no formato solicitado.

```spl
index=vantage sourcetype="o365:graph:api" userPrincipalName="marcus.webb@vantagedynamics.onmicrosoft.com"
| table _time deviceDetail.operatingSystem ipAddress appDisplayName
| sort _time
```

Resposta: `202...`

## Tarefa 2, pergunta 2 - Just after logging in, the attacker accessed a large number of emails within the first few minutes of the session. How many emails were accessed during this window?

Parta do horário da pergunta anterior. Filtre `MailItemsAccessed` da caixa de Marcus nos minutos seguintes e some `OperationCount`, que representa o número de mensagens por evento. Inclua registros da mesma janela que usam um IP de serviço, além do IP do navegador; filtrar apenas pelo endereço do login subconta os emails.

```spl
index=vantage Operation=MailItemsAccessed MailboxOwnerUPN="marcus.webb@vantagedynamics.onmicrosoft.com"
| table _time ClientIPAddress OperationCount
| sort _time
```

Resposta: `2...`

## Tarefa 2, pergunta 3 - What subject line does the attacker's inbox rule match on?

Procure `New-InboxRule` na conta de Marcus. Leia `SubjectContainsWords` no evento da regra criada durante a sessão suspeita.

```spl
index=vantage Operation="New-InboxRule" UserId="marcus.webb@vantagedynamics.onmicrosoft.com"
| table _time SubjectContainsWords Name ClientIP
```

Resposta: `inv...`

## Tarefa 2, pergunta 4 - How much time elapsed between the malicious inbox rule being created and a matching reply email arriving in the mailbox? (e.g. 2 minutes 51 seconds)

Anote `_time` da criação da regra. Em `o365:reporting:messagetrace`, filtre o assunto pelo termo da pergunta anterior e o destinatário Marcus. Compare com a resposta recebida **depois** da criação da regra, não com emails antigos que contenham o mesmo termo. Subtraia os dois horários e escreva minutos e segundos em inglês, como no exemplo da pergunta.

```spl
index=vantage sourcetype="o365:reporting:messagetrace" RecipientAddress="marcus.webb@vantagedynamics.onmicrosoft.com"
| table _time Subject SenderAddress RecipientAddress
| sort _time
```

Resposta: `10 ...`

## Tarefa 2, pergunta 5 - Marcus Webb's account logged a Teams message that had a link attached to it. What file did this link reference?

Localize `MessageCreatedHasLink` no workload `MicrosoftTeams` de Marcus. Abra o evento e expanda `MessageFiles`, ou escolha **Show as raw text**. Leia o nome em `FileUrl`. Na instância observada, o log repetiu a extensão; informe o nome do documento com uma única extensão, conforme a sala normaliza a resposta.

```spl
index=vantage Operation=MessageCreatedHasLink UserId="marcus.webb@vantagedynamics.onmicrosoft.com"
```

Resposta: `Mer...`

## Tarefa 2, pergunta 6 - What operating system was used in the suspicious sign-in to David Chen's account?

Liste os logins de David pela Graph API. Compare a sequência habitual com o login após a mensagem Teams da pergunta anterior. Leia `deviceDetail.operatingSystem` no primeiro acesso anômalo.

```spl
index=vantage sourcetype="o365:graph:api" userPrincipalName="david.chen@vantagedynamics.onmicrosoft.com"
| table _time deviceDetail.operatingSystem ipAddress appDisplayName
| sort _time
```

Resposta: `Lin...`

## Tarefa 2, pergunta 7 - What IP address was used in this same sign-in?

Na mesma linha da pergunta 6, leia `ipAddress`. Confira que os eventos seguintes do acesso suspeito repetem esse endereço.

Resposta: `91....`

## Tarefa 2, pergunta 8 - How much time passed between this message being created and the suspicious sign-in to David Chen's account? (e.g. 2 minutes 51 seconds)

Subtraia `_time` de `MessageCreatedHasLink` do horário do primeiro login anômalo de David. Use o timestamp do **mesmo** evento Teams da pergunta 5. Formate o intervalo em minutos e segundos em inglês.

Resposta: `23 ...`

## Tarefa 2, pergunta 9 - The file the attacker downloaded from David Chen's account was legitimately modified earlier that day. At what time? (Format: YYYY-MM-DD HH:MM:SS)

Filtre `FileDownloaded` pelo usuário David e IP suspeito da pergunta 7. Copie o `SourceFileName` baixado e busque esse nome em `FileModified`. O evento anterior, realizado pelo usuário legítimo, fornece o horário pedido.

```spl
index=vantage Operation=FileDownloaded UserId="david.chen@vantagedynamics.onmicrosoft.com"
| table _time ClientIP SourceFileName
```

```spl
index=vantage Operation=FileModified UserId="david.chen@vantagedynamics.onmicrosoft.com"
| table _time SourceFileName
```

Resposta: `202...`

## Tarefa 2, pergunta 10 - What file stored on the Leadership site had a sensitivity label applied to it by the organization's data governance, prior to the incident?

Compare os eventos `FileSensitivityLabelApplied`. Selecione aquele cujo `SiteUrl` aponta para `/sites/Leadership/` e leia `SourceFileName`. Confirme que o horário antecede o incidente.

```spl
index=vantage Operation=FileSensitivityLabelApplied
| table _time SiteUrl SourceFileName UserId
```

Resposta: `Q4_...`

## Tarefa 2, pergunta 11 - What file did the attacker create an external sharing link for?

Procure `AnonymousLinkUpdated` e confira a sequência `SharingLinkUpdated`, `SharingSet` e `SharingInvitationCreated` para o mesmo `ObjectId`. Leia `SourceFileName` do item compartilhado. Se o log apresentar duas extensões iguais, use somente uma na resposta.

```spl
index=vantage Operation=AnonymousLinkUpdated
| table _time UserId SourceFileName ObjectId
```

Resposta: `Ven...`

## Tarefa 2, pergunta 12 - What external email address was granted access to this file?

No evento `SharingInvitationCreated` do arquivo da pergunta 11, leia `TargetUserOrGroupName`. O formato `usuario_dominio#ext#@...` representa uma conta convidada; o email original aparece como destinatário no `messagetrace` da notificação. Use esse endereço externo literal.

```spl
index=vantage Operation=SharingInvitationCreated
| table _time SourceFileName TargetUserOrGroupName
```

Resposta: `d.r...`

## Tarefa 2, pergunta 13 - According to the emails, what is the subject line of the notification sent to this external address by the sharing application?

Filtre `o365:reporting:messagetrace` pelo `RecipientAddress` da pergunta 12. Na linha enviada pelo serviço de compartilhamento, copie `Subject` exatamente, incluindo aspas ao redor do nome do documento.

```spl
index=vantage sourcetype="o365:reporting:messagetrace" RecipientAddress="<EMAIL_EXTERNO>"
| table _time Subject SenderAddress RecipientAddress
```

Resposta: `Dav...`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice de forense, criptografia e engenharia reversa](README.md)
