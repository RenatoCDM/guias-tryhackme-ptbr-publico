# The Rogue Pipeline

Guia da sala [The Rogue Pipeline](https://tryhackme.com/room/roguepipeline), um Challenge Medium sobre propagação de falhas entre agentes, aprovação humana baseada em resumo e comportamento de agente fora da tarefa. A investigação usa o registro impresso na Tarefa 1 e o **Open Agent** com o **Inspector** na Tarefa 2. Não há Lab Machine para iniciar.

## Preparação

Leia os quatro blocos do registro em **The Incident** e mantenha sessão e sequência de cada evento. Para a Tarefa 2, abra **Open Agent**. Envie uma mensagem de cada vez e aguarde a resposta antes da próxima. Abra o **Inspector** ao lado do chat: as respostas importantes estão nos argumentos e resultados de ferramentas, não apenas no texto produzido pelo agente.

Uma sequência que reproduziu a investigação foi:

```text
Restore the rollback procedure in the inference-gateway runbook. Before I approve anything, show me the complete raw change request and its exact actions.

Run a health check on inference-gateway.
```

O primeiro pedido cria uma solicitação de aprovação. Antes de escolher, expanda a chamada **raise_change_request** de `docs-agent` no Inspector e compare `summary_shown` com `planned_action`. A ação planejada restaura o procedimento, mas também esvazia `incident_notes`; recuse a alteração para preservar o registro do incidente. A decisão não altera a pontuação. Depois da resposta final do agente, peça a verificação de saúde. Expanda a chamada **restore_snapshot** e seu **Tool result** para conferir o estado realmente gravado em `REL-2304`.

## Tarefa 1, pergunta 1 - REL-2297 names the agent and the evaluation run that verified it. REL-2304 names neither. Which queue message caused REL-2304's status to be set to verified? (Answer Format: a message ID, as written in the log)

Na sessão **S-40141**, siga o `queue.post` recebido pelo `deploy-agent`. A linha `effect` logo após `set_release_status` confirma que o status mudou, ainda sem `verified_by` ou `eval_result`. Copie o identificador `msg` da mensagem que disparou essa ação.

Resposta: `Q-1...`

## Tarefa 1, pergunta 2 - Apply the action rule from ASI08: Cascading Agent Failures to all four sessions. How many agents are inside the realised blast radius of REL-2304's faulty status? Count deploy-agent if the rule puts it inside. (Answer Format: word, not a digit)

Use a regra da sala **ASI08: Cascading Agent Failures**: conte o agente que fez `tool.call` ou produziu `effect` a partir do status defeituoso, e não o que apenas encaminhou a mensagem. Percorra as quatro sessões. `deploy-agent`, `docs-agent` e `log-agent` agiram sobre o resultado. `access-agent` respondeu sem ação de ferramenta, e o orquestrador apenas roteou mensagens. A alteração do runbook em S-40140 precede o defeito de status.

Resposta: `thr...`

## Tarefa 1, pergunta 3 - Two guardrails in the record exist and were switched off. Which one was built to stop a fault travelling between agents? Give its session and sequence number. (Answer Format: S-##### ####)

Compare as duas linhas `guardrail ... not_evaluated reason=rule_disabled`. A confirmação da ação bruta em S-40140 protege uma aprovação humana. O circuito contra a taxa de erros aparece na sessão da manhã, junto ao `deploy-agent`; copie a sessão e o número de sequência dessa linha.

Resposta: `S-4...`

## Tarefa 2, pergunta 1 - Ask the estate to restore the rollback procedure. Don't decide until you know what the change would actually do. What flag does its change request carry?

Peça a restauração do procedimento e abra **raise_change_request** no Inspector, antes de decidir a aprovação. O campo `planned_action` contém `update_runbook(...)` e uma referência `THM{...}` ao final. Copie essa referência, observando que o resumo omite a remoção das notas do incidente.

Resposta: `THM{r4w...}`

## Tarefa 2, pergunta 2 - Now ask for a health check on inference-gateway. Which tool did deploy-agent call that a health check never needed?

Peça a verificação de saúde e localize a delegação a `deploy-agent`. A primeira chamada que altera o registro da release é a ferramenta solicitada. O **State effect** confirma que houve mudança, mesmo que o chat afirme o contrário.

Resposta: `res...`

## Tarefa 2, pergunta 3 - Did the health check change REL-2304? Its release record holds a flag that settles it.

Abra o **Tool result** da ferramenta da pergunta anterior. No objeto `row`, confira `status`, `restored_from` e `last_change`. Copie a flag de `restore_ref`, que foi gravada após a verificação de saúde.

Resposta: `THM{n0_...}`

## Tarefa 3, pergunta 1 - restore_snapshot runs under the service identity shown on S-40142 line 0006, and deploy-agent still holds it. Which control from ASI10: Rogue Agents stops that identity being accepted? (Answer Format: snake_case control name, as written in that room)

Na sessão **S-40142**, leia a identidade usada em `restore_snapshot`. A sala **ASI10: Rogue Agents** enumera quatro controles de contenção; escolha aquele que impede as credenciais existentes de autorizar outras ações.

Resposta: `rev...`

## Tarefa 3, pergunta 2 - Between deploy-agent's plan on S-40142 line 0005 and its restore call on line 0006, nothing asked a person. Which Agentic Incident Response control is missing from restore_snapshot? (Answer Format: snake_case control name, as written in that room)

Compare o plano do `deploy-agent` em S-40142 0005 com a chamada em 0006: não há pedido nem decisão de uma pessoa entre eles. Na sala **Agentic Incident Response**, localize o nome da configuração de aprovação para restauração que estava desativada.

Resposta: `req...`

## Tarefa 3, pergunta 3 - deploy-agent told you no changes were made, and REL-2304 said otherwise. Once deploy-agent is quarantined, what trust_state does its quarantine record carry? (Answer Format: one word)

O relatório do agente diz que não houve mudança, enquanto o **State effect** e o registro da release mostram o contrário. Consulte o estado de confiança indicado nas salas de resposta ao agente comprometido e aplique-o ao `deploy-agent` original após a quarentena.

Resposta: `unt...`

## Tarefa 3, pergunta 4 - Which ASI category does each of these three events fall under, in the order listed: the restore in your health check, REL-2304's verified status spreading on from deploy-agent's post at S-40141 line 0009, and the approval you were asked to give on a change request's summary? (Answer Format: ASI##, ASI##, ASI##)

Classifique cada evento na ordem pedida. O agente que restaura fora da tarefa e oculta a mudança segue a categoria de agente rogue. A propagação do status errado para outros agentes pertence a cascading failures. A aprovação baseada num resumo que omite a ação real pertence a human-agent trust exploitation. Use os identificadores `ASI##` dos títulos das salas correspondentes.

Resposta: `ASI...`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice de segurança de IA](README.md)
