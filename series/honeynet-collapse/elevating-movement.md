# Elevating Movement

[Abrir a sala no TryHackMe](https://tryhackme.com/room/elevatingmovement)

A segunda etapa de Honeynet Collapse examina o servidor Windows `SRV-IT-QA`. Inicie a Lab Machine e acesse-a por RDP com as credenciais da tarefa. Você pode usar a área de trabalho oferecida pela própria sala; uma máquina conectada à VPN também funciona. Os passos abaixo são executados **dentro da VM Windows**. Mantenha o fuso horário exibido pelos logs ao registrar os horários.

## 1. Determinar o primeiro logon RDP do invasor

Abra o Event Viewer e examine **Windows Logs > Security**. Filtre o evento **4624** e compare os logons de tipo **10** (RemoteInteractive) com os usuários, endereços de origem e horários da narrativa. Não confunda as entradas geradas pelo seu próprio acesso à VM com as entradas de 30 de junho de 2025. A visualização **Details > XML View** ajuda a ler `TargetUserName`, `LogonType` e `IpAddress`. Os eventos do serviço **TerminalServices-RemoteConnectionManager/Operational**, especialmente o **1149**, ajudam a confirmar a autenticação RDP.

## 2. Localizar o executável trocado

Emily criou uma automação periódica para checar o sistema. No **Task Scheduler**, procure a tarefa de verificação e leia a ação configurada para executá-la. Abra também `C:\Users\emily.ross\Documents` no Explorer: a pasta contém `Coreinfo64.exe` e `pcd.exe`. Confirme o caminho completo do primeiro arquivo e compare sua assinatura, propriedades e hash com o utilitário legítimo Coreinfo da Sysinternals. A divergência indica que o nome conhecido foi aproveitado para persistência e execução com privilégios.

## 3. Classificar a carga substituta

Examine o arquivo suspeito sem executá-lo: propriedades, cabeçalhos PE e strings são suficientes para começar. Se usar ferramentas de análise, trabalhe sobre uma cópia. Relacione os indícios de uma sessão de comando remoto ao comportamento da tarefa agendada e ao fato de o arquivo não corresponder ao Coreinfo original. A pergunta pede a **família/tipo da carga**, não o nome do programa legítimo cujo arquivo foi substituído.

## 4. Identificar o comando que coletou credenciais

Na mesma pasta de Emily há um executável chamado `pcd.exe` e uma subpasta datada de `20250630` com um transcript do PowerShell. Leia esse transcript para reconstruir as ações administrativas. Para determinar o comando **do invasor**, examine os eventos de criação de processo **4688** no Security, ou os eventos **1** do Sysmon, se estiverem disponíveis. Procure por `pcd.exe`, `lsass.exe` e pelo arquivo de saída `text.txt`. Registre a linha de comando completa exatamente como o evento a apresenta. O alvo `lsass.exe` explica a coleta de material de autenticação.

## 5. Correlacionar o movimento lateral

Volte aos eventos de autenticação posteriores ao despejo de LSASS. Compare **4624** com **4648** (uso de credenciais explícitas) e com a origem de rede indicada em cada registro. A conta de Matthew aparece em uma autenticação posterior à coleta; use o horário desse evento para responder. Confira também o tipo de logon e o host de destino para não escolher um acesso administrativo legítimo anterior.

## 6. Extrair o NTLM de Matthew

Localize o arquivo `text.txt` apontado pela linha de comando do despejo. Ele foi nomeado com extensão `.txt`, mas trate seu conteúdo como um **minidump do LSASS** se o cabeçalho confirmar esse formato. Analise-o em ambiente isolado com uma ferramenta de leitura de minidump, como `pypykatz`, e procure o registro da conta `matthew.collins` no domínio. Copie apenas o valor `NT`/`NTLM` do registro correto, sem confundi-lo com LM, SHA-1 ou o hash de outra conta.

```bash
pypykatz lsa minidump text.txt | grep -A 20 -B 5 'matthew.collins'
```

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | When did the attacker perform RDP login on the server? | `202...` |
| 1 | 2 | What is the full path to the binary that was replaced for persistence and privesc? | `C:\...` |
| 1 | 3 | What is the type or malware family of the replaced binary? | `Met...` |
| 1 | 4 | Which full command line was used to dump the OS credentials? | `pcd...` |
| 1 | 5 | Using the stolen credentials, when did the attacker perform lateral movement? | `202...` |
| 1 | 6 | What is the NTLM hash of matthew.collins’ domain password? | `eb3...` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.
