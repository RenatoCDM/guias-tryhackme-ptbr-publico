# MS Sentinel: Just Looking

Guia para a sala [MS Sentinel: Just Looking](https://tryhackme.com/room/justlooking), do path Defending Azure. O exercício usa uma assinatura Azure temporária, um workspace do Microsoft Sentinel e registros históricos de autenticação e auditoria.

## 1. Preparar o laboratório

Na tarefa 1, abra **Cloud Details > Environment > Join Lab**. Copie o usuário e a **Temporary Access Pass** exibidos em **Credentials**. Entre no [portal Azure](https://portal.azure.com/) com essa conta temporária e abra o workspace do Microsoft Sentinel criado para a sua instância. O nome do workspace começa com `law-lab-`; o identificador da assinatura muda entre sessões. O laboratório é removido 60 minutos após a entrada.

Na versão atual da sala, os registros e as cinco regras já estão preparados. Não há botões **Ingest Logs** ou **Deploy Rules** nas instruções. A conta do laboratório tem acesso de leitura ao workspace. Se as regras ou os incidentes não aparecerem, atualize o portal e amplie o intervalo para **Últimos 7 dias** antes de recorrer a **Resource groups > seu grupo > Deployments** para conferir o estado.

## 2. Ajustar o período e conferir as tabelas

Em **Sentinel > Logs**, feche o catálogo de consultas se ele cobrir o editor e selecione **Modo KQL**. Defina o intervalo como **Últimos 7 dias**: o próprio enunciado diz que os registros foram inseridos quando o laboratório foi criado, possivelmente no dia anterior. O intervalo padrão de 24 horas pode omitir linhas.

Execute separadamente:

```kusto
SigninLogs_CL | count
```

```kusto
AuditLogs_CL | count
```

Use os números apresentados na coluna `Count` para as duas perguntas da tarefa 2. O atalho de execução do editor é `Shift+Enter`.

## 3. Examinar as regras analíticas

Em **Sentinel > Configuration > Analytics**, procure os nomes das regras da sala. Elas aparecem como **Disabled**, mas podem ser abertas para conferir a consulta KQL, a frequência, as táticas e as técnicas MITRE. Se a implantação tiver falhado, abra **Resource groups > seu grupo > Deployments > implantação das regras > Template**: o modelo da própria instância contém as mesmas definições. Use a busca do navegador pelos títulos das regras.

As cinco perguntas da tarefa 3 pedem campos diferentes do modelo:

| Regra | Campo a examinar | Como interpretar |
| --- | --- | --- |
| Account Created and Deleted in Short Timeframe | `subTechniques` | Copie o identificador MITRE, incluindo o ponto e o sufixo. |
| Attempts to sign in to disabled accounts | `queryFrequency` | Converta a duração ISO 8601 `PTnH` em horas, usando `n` como a quantidade de horas. |
| Explicit MFA Deny | `query` | Leia o valor do filtro `ResultType`. |
| Brute force attack against Azure Portal | `query` | Leia a cadeia usada no filtro `AppDisplayName_s`. |
| Privileged Role Assigned Outside PIM | `query` | Leia a cadeia usada no filtro `Category`. |

## 4. Investigar contas criadas e excluídas

Liste as operações de auditoria e depois filtre as exclusões:

```kusto
AuditLogs_CL
| summarize Eventos=count() by OperationName
| order by Eventos desc
```

```kusto
AuditLogs_CL
| where OperationName == "Delete user"
| extend Iniciador=tostring(todynamic(InitiatedBy_s).app.displayName),
         Alvo=tostring(todynamic(TargetResources_s)[0].userPrincipalName)
| project Iniciador, Alvo, AdditionalDetails_s
```

Conte os alvos distintos criados e excluídos dentro do intervalo da regra. `InitiatedBy_s` mostra o aplicativo responsável. Em `AdditionalDetails_s`, procure o `User-Agent` da automação e o identificador após a palavra `workflow`. O sufixo de UPN é a parte depois de `@` nos alvos. A tática está no campo `tactics` da regra **Account Created and Deleted in Short Timeframe**.

## 5. Investigar tentativa de acesso a conta desativada

A regra **Attempts to Sign in to Disabled Accounts** filtra um código `ResultType`. Use-o para localizar o registro correspondente:

```kusto
SigninLogs_CL
| where ResultType == "<RESULTTYPE_DA_REGRA>"
| project IPAddress, UserPrincipalName_s, ResultType,
          LocationDetails_s
```

O campo `LocationDetails_s` é JSON. A propriedade `city` fornece a cidade. A consulta abaixo a extrai diretamente:

```kusto
SigninLogs_CL
| where ResultType == "<RESULTTYPE_DA_REGRA>"
| extend Cidade=tostring(todynamic(LocationDetails_s).city)
| project IPAddress, Cidade, UserPrincipalName_s, ResultType
```

## 6. Investigar MFA negado

Abra a regra **Explicit MFA Deny** para ler a tática, a técnica MITRE e o código de erro. Consulte os registros que correspondem ao código:

```kusto
SigninLogs_CL
| where ResultType == "<RESULTTYPE_DA_REGRA>"
| project UserPrincipalName_s, ResultType,
          ConditionalAccessPolicies_s, MfaDetail_s, UserAgent_s
```

Em `ConditionalAccessPolicies_s`, leia `displayName` da política que exigiu MFA. Em `MfaDetail_s`, leia `authMethod`. Em `UserAgent_s`, identifique a versão do navegador no fim da cadeia; a pergunta pede somente a versão. Para contar as entidades mapeadas, abra o incidente no Sentinel e examine **Entities**. O número de tipos em `entityMappings` da regra não substitui a contagem de entidades efetivamente associadas ao incidente.

## 7. Investigar a atribuição de função privilegiada

Consulte os eventos de gerenciamento de função e inspecione o JSON do iniciador e dos alvos:

```kusto
AuditLogs_CL
| where Category == "RoleManagement"
| project OperationName, InitiatedBy_s, TargetResources_s
```

Filtre mentalmente ou por KQL `OperationName == "Add member to role"`. Em `InitiatedBy_s.user`, identifique `userPrincipalName` e `ipAddress`. Em `TargetResources_s[0]`, leia `userPrincipalName` e a propriedade modificada `Role.DisplayName`. Compare os eventos de inclusão para encontrar o outro usuário alvo. O nome da tabela consultada é a resposta da pergunta sobre a origem do evento.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | I have successfully started the challenge lab and logged in to the Azure portal. | Sem resposta (Check) |
| 2 | 1 | What's the row count for SigninLogs_CL table? | `9...` |
| 2 | 2 | What's the row count for AuditLogs_CL table? | `...` |
| 2 | 3 | Key combination for running KQL queries in Query Editor? _____ + Enter | `Shi...` |
| 3 | 1 | MITRE ATT&CK sub-technique for rule: Account Created and Deleted in Short Timeframe | `T10...` |
| 3 | 2 | Rule frequency (in hrs) for rule: Attempts to sign in to disabled accounts | `...` |
| 3 | 3 | ResultType filter in rule: Explicit MFA Deny | `500...` |
| 3 | 4 | AppDisplayName filter in rule: Brute force attack against Azure Portal | `Azu...` |
| 3 | 5 | Category filter in rule: Privileged Role Assigned Outside PIM | `Rol...` |
| 4 | 1 | How many accounts were created and deleted in a short time frame? | `...` |
| 4 | 2 | Which entity deleted these accounts? | `thm...` |
| 4 | 3 | Tactic for this incident? | `Ini...` |
| 4 | 4 | Workflow Id involved in this incident? | `b3f...` |
| 4 | 5 | UPNSuffix | `try...` |
| 5 | 1 | What's the IP Address involved in this incident? | `181...` |
| 5 | 2 | IP Geolocation (City) | `Mia...` |
| 5 | 3 | Disabled account? | `mar...` |
| 5 | 4 | ResultType filter in rule? | `500...` |
| 6 | 1 | Tactic for this incident? | `Cre...` |
| 6 | 2 | How about its technique? | `Bru...` |
| 6 | 3 | What's the error code when MFA is denied? | `500...` |
| 6 | 4 | What's the name of the Access Policy that triggered this MFA during authentication? | `Sec...` |
| 6 | 5 | Which authentication method was used for this MFA? | `Mob...` |
| 6 | 6 | Browser version of the device initiated this authentication? | `125...` |
| 6 | 7 | How many entities are mapped in this incident? | `...` |
| 7 | 1 | Which UPN escalated Marcus' privileges? | `bre...` |
| 7 | 2 | Which privileged role has been assigned to Marcus? | `Pri...` |
| 7 | 3 | In which source table has this privilege escalation been logged? | `Aud...` |
| 7 | 4 | Which other user has been a target? | `usr...` |
| 7 | 5 | What's the initiating IP Address? | `2.5...` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.
