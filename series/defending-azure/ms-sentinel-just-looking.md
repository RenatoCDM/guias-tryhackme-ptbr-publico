# MS Sentinel: Just Looking

Guia para a sala [MS Sentinel: Just Looking](https://tryhackme.com/room/justlooking), do path Defending Azure. O exercício usa uma assinatura Azure temporária, um workspace do Microsoft Sentinel e registros históricos de autenticação e auditoria.

## 1. Preparar o laboratório

Na tarefa 1, abra **Cloud Details > Environment > Join Lab**. Copie o usuário e a **Temporary Access Pass** exibidos em **Credentials**. Entre no [portal Azure](https://portal.azure.com/) com essa conta temporária e abra o workspace do Microsoft Sentinel criado para a sua instância. O nome do workspace começa com `law-lab-`; o identificador da assinatura muda entre sessões. O laboratório é removido 60 minutos após a entrada.

Na versão atual da sala, os registros e as cinco regras já estão preparados. Não há botões **Ingest Logs** ou **Deploy Rules** nas instruções. A conta do laboratório tem acesso de leitura ao workspace. Se as regras ou os incidentes não aparecerem, atualize o portal e amplie o intervalo para **Últimos 7 dias** antes de recorrer a **Resource groups > seu grupo > Deployments** para conferir o estado.

### Tarefa 1, pergunta 1 - I have successfully started the challenge lab and logged in to the Azure portal.

Confirme que **Cloud Details** mostra o laboratório ativo e que o portal abriu com a conta temporária apresentada em **Credentials**. Marque a etapa de inicialização.

Resposta: sem entrada; clique em **Check**.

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

### Tarefa 2, pergunta 1 - What's the row count for SigninLogs_CL table?

Em **Sentinel > Logs**, execute `SigninLogs_CL | count` com intervalo de sete dias. Leia o número em `Count`, incluindo todos os registros da tabela.

Resposta: `9...`

### Tarefa 2, pergunta 2 - What's the row count for AuditLogs_CL table?

No mesmo editor e intervalo, execute `AuditLogs_CL | count`. Use o número retornado na coluna `Count`, sem somar os tipos de operação.

Resposta: `5...`

### Tarefa 2, pergunta 3 - Key combination for running KQL queries in Query Editor? _____ + Enter

No editor KQL, passe o cursor sobre **Run** para conferir o atalho, ou execute uma das consultas acima pelo teclado. Preencha somente o nome da tecla modificadora que antecede Enter.

Resposta: `Shi...`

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

### Tarefa 3, pergunta 1 - MITRE ATT&CK sub-technique for rule: Account Created and Deleted in Short Timeframe

Abra essa regra em **Analytics** e leia o campo `subTechniques` no mapeamento MITRE. Copie o identificador completo com ponto e sufixo; se a regra não abrir, procure o mesmo campo no **Template** da implantação.

Resposta: `T10...`

### Tarefa 3, pergunta 2 - Rule frequency (in hrs) for rule: Attempts to sign in to disabled accounts

Na regra de contas desativadas, leia `queryFrequency`. Converta o valor ISO 8601 `PTnH` em horas; envie apenas o algarismo da quantidade.

Resposta: `...`

### Tarefa 3, pergunta 3 - ResultType filter in rule: Explicit MFA Deny

Abra a consulta `query` da regra **Explicit MFA Deny** e localize a cláusula `ResultType ==`. O código numérico depois do operador é a resposta.

Resposta: `500...`

### Tarefa 3, pergunta 4 - AppDisplayName filter in rule: Brute force attack against Azure Portal

Na consulta da regra de força bruta, procure a comparação com `AppDisplayName_s`. Copie o texto entre aspas usado como filtro, sem a sintaxe KQL.

Resposta: `Azu...`

### Tarefa 3, pergunta 5 - Category filter in rule: Privileged Role Assigned Outside PIM

Na regra de atribuição privilegiada, encontre a condição sobre `Category`. Envie somente o valor de texto à direita da comparação.

Resposta: `Rol...`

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

### Tarefa 4, pergunta 1 - How many accounts were created and deleted in a short time frame?

Filtre `AuditLogs_CL` pelo par de operações de criação e exclusão dentro do intervalo definido pela regra. Conte os UPNs distintos que aparecem nas duas operações, evitando contar dois eventos da mesma conta como duas contas.

Resposta: `...`

### Tarefa 4, pergunta 2 - Which entity deleted these accounts?

Na consulta de `Delete user` mostrada acima, expanda `InitiatedBy_s` e leia `app.displayName` nos eventos de exclusão. O nome do aplicativo iniciador é a entidade pedida.

Resposta: `thm...`

### Tarefa 4, pergunta 3 - Tactic for this incident?

Abra a regra **Account Created and Deleted in Short Timeframe** e confira o campo `tactics` do mapeamento MITRE. Use a tática dessa regra associada ao incidente.

Resposta: `Ini...`

### Tarefa 4, pergunta 4 - Workflow Id involved in this incident?

Expanda `AdditionalDetails_s` de um dos registros de exclusão vinculados ao incidente. Localize a palavra `workflow` no User-Agent e copie o identificador seguinte, sem pontuação adicional.

Resposta: `b3f...`

### Tarefa 4, pergunta 5 - UPNSuffix

Na coluna `Alvo` da consulta de exclusão, leia `userPrincipalName`. A resposta é a parte do UPN situada depois de `@`, comum aos usuários afetados.

Resposta: `try...`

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

### Tarefa 5, pergunta 1 - What's the IP Address involved in this incident?

Filtre `SigninLogs_CL` pelo `ResultType` da regra de conta desativada e leia `IPAddress` do registro correspondente. Não use o IP de outros incidentes da tabela.

Resposta: `181...`

### Tarefa 5, pergunta 2 - IP Geolocation (City)

No mesmo registro, extraia `city` do JSON `LocationDetails_s` com a segunda consulta KQL acima. Envie o nome da cidade.

Resposta: `Mia...`

### Tarefa 5, pergunta 3 - Disabled account?

Projete `UserPrincipalName_s` no registro de falha da conta desativada. Copie o UPN completo do usuário que tentou autenticar.

Resposta: `mar...`

### Tarefa 5, pergunta 4 - ResultType filter in rule?

Abra **Attempts to Sign in to Disabled Accounts** e leia a comparação com `ResultType` na consulta da regra. Confira que esse código seleciona o registro usado nas três perguntas anteriores.

Resposta: `500...`

## 6. Investigar MFA negado

Abra a regra **Explicit MFA Deny** para ler a tática, a técnica MITRE e o código de erro. Consulte os registros que correspondem ao código:

```kusto
SigninLogs_CL
| where ResultType == "<RESULTTYPE_DA_REGRA>"
| project UserPrincipalName_s, ResultType,
          ConditionalAccessPolicies_s, MfaDetail_s, UserAgent_s
```

Em `ConditionalAccessPolicies_s`, leia `displayName` da política que exigiu MFA. Em `MfaDetail_s`, leia `authMethod`. Em `UserAgent_s`, identifique a versão do navegador no fim da cadeia; a pergunta pede somente a versão. Para contar as entidades mapeadas, abra o incidente no Sentinel e examine **Entities**. O número de tipos em `entityMappings` da regra não substitui a contagem de entidades efetivamente associadas ao incidente.

### Tarefa 6, pergunta 1 - Tactic for this incident?

Em **Analytics**, abra **Explicit MFA Deny** e leia a tática configurada no mapeamento MITRE da regra vinculada ao incidente.

Resposta: `Cre...`

### Tarefa 6, pergunta 2 - How about its technique?

Na mesma regra, confira o nome da técnica MITRE. Envie o nome por extenso mostrado no painel, sem o identificador numérico.

Resposta: `Bru...`

### Tarefa 6, pergunta 3 - What's the error code when MFA is denied?

Leia o código em `ResultType` da regra **Explicit MFA Deny** e valide-o na consulta de `SigninLogs_CL` exibida acima.

Resposta: `500...`

### Tarefa 6, pergunta 4 - What's the name of the Access Policy that triggered this MFA during authentication?

Expanda `ConditionalAccessPolicies_s` no registro selecionado e leia `displayName` da política que exigiu MFA.

Resposta: `Sec...`

### Tarefa 6, pergunta 5 - Which authentication method was used for this MFA?

No mesmo registro de autenticação, expanda `MfaDetail_s` e leia a propriedade `authMethod`.

Resposta: `Mob...`

### Tarefa 6, pergunta 6 - Browser version of the device initiated this authentication?

Leia `UserAgent_s` do evento MFA e extraia apenas a versão do navegador, sem seu nome ou o restante do User-Agent.

Resposta: `125...`

### Tarefa 6, pergunta 7 - How many entities are mapped in this incident?

Abra o incidente **Explicit MFA Deny** em **Sentinel > Incidents > Entities** e conte as entidades efetivamente associadas. O número de tipos de `entityMappings` na regra não substitui essa contagem.

Resposta: `...`

## 7. Investigar a atribuição de função privilegiada

Consulte os eventos de gerenciamento de função e inspecione o JSON do iniciador e dos alvos:

```kusto
AuditLogs_CL
| where Category == "RoleManagement"
| project OperationName, InitiatedBy_s, TargetResources_s
```

Filtre mentalmente ou por KQL `OperationName == "Add member to role"`. Em `InitiatedBy_s.user`, identifique `userPrincipalName` e `ipAddress`. Em `TargetResources_s[0]`, leia `userPrincipalName` e a propriedade modificada `Role.DisplayName`. Compare os eventos de inclusão para encontrar o outro usuário alvo. O nome da tabela consultada é a resposta da pergunta sobre a origem do evento.

### Tarefa 7, pergunta 1 - Which UPN escalated Marcus' privileges?

Nos registros `AuditLogs_CL` com `OperationName == "Add member to role"`, expanda `InitiatedBy_s.user.userPrincipalName`. Escolha o evento cujo alvo é Marcus e leia o UPN do iniciador.

Resposta: `bre...`

### Tarefa 7, pergunta 2 - Which privileged role has been assigned to Marcus?

No mesmo evento, expanda `TargetResources_s[0].modifiedProperties` e localize `Role.DisplayName`. Esse é o nome da função concedida a Marcus.

Resposta: `Pri...`

### Tarefa 7, pergunta 3 - In which source table has this privilege escalation been logged?

O evento de atribuição é retornado pela consulta de gerenciamento de função mostrada acima. Envie o nome exato da tabela KQL que contém o registro.

Resposta: `Aud...`

### Tarefa 7, pergunta 4 - Which other user has been a target?

Compare os eventos `Add member to role` da consulta. Depois de separar o alvo Marcus, leia `TargetResources_s[0].userPrincipalName` do outro evento de atribuição.

Resposta: `usr...`

### Tarefa 7, pergunta 5 - What's the initiating IP Address?

No evento de Marcus, expanda `InitiatedBy_s.user.ipAddress`. Use esse IP de origem, sem confundi-lo com o IP do incidente de conta desativada.

Resposta: `2.5...`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.
