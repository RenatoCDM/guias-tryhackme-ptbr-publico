# Investigating Windows

[Sala na TryHackMe](https://tryhackme.com/room/investigatingwindows) · Challenge · Windows forensics

## Objetivo e acesso

Investigue uma instalação do Windows Server já comprometida e reconstrua a atividade do invasor pelos artefatos locais. Inicie apenas a máquina do laboratório e conecte por RDP com as credenciais fornecidas na própria sala. A máquina pode demorar alguns minutos para iniciar e não responde a ICMP. Uma Kali local com VPN pode ser usada como cliente RDP; a AttackBox não é necessária. Registre as evidências antes de alterar o sistema, especialmente o log de Segurança.

As 16 perguntas podem ser resolvidas com ferramentas nativas. Os comandos abaixo são de **leitura**. Execute-os em PowerShell ou CMD na máquina da sala.

## Sistema, contas e último acesso

```powershell
systeminfo | findstr /i "OS Name OS Version"
net user
net user John
net user Jenny
Get-LocalGroupMember -Group ((Get-LocalGroup | Where-Object { $_.SID.Value -eq 'S-1-5-32-544' }).Name)
reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Authentication\LogonUI" /v LastLoggedOnUser
```

Use `systeminfo` para o nome e ano do sistema. Diferencie o **último usuário da interface de logon**, registrado em `LastLoggedOnUser`, do último acesso de John em `net user John`. A saída de `net user Jenny` também informa se ela já entrou na máquina. Para os dois administradores adicionais, leia a composição do grupo, exclua a conta administrativa padrão pedida no enunciado e informe os nomes em ordem alfabética. Uma conta de serviço do ambiente pode aparecer no grupo; relacione a resposta ao par de contas suspeitas observado na sala.

## Inicialização e persistência

```powershell
reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run"
schtasks /query /fo LIST /v
schtasks /query /tn "<TAREFA_SUSPEITA>" /fo LIST /v
```

A chave `Run` contém um programa executado na inicialização e um IP interno. Não confunda esse IP com o servidor externo de comando e controle solicitado em outra pergunta. Entre as tarefas agendadas, procure uma com nome de manutenção e inspecione a **ação**, frequência, usuário de execução e argumento de porta. Para a pergunta sobre arquivo, forneça apenas o nome do script da ação, sem seu caminho completo.

## Linha do tempo e ferramenta de credenciais

```powershell
Get-ChildItem C:\TMP -Force | Sort-Object LastWriteTime
Get-Content C:\TMP\mim-out.txt -TotalCount 30
wevtutil qe Security /q:"*[System[(EventID=4672)]]" /rd:false /f:text
```

Compare os horários dos arquivos em `C:\TMP`, as datas de alteração das contas e o início da tarefa agendada para estabelecer o dia do comprometimento. O executável de coleta de senhas tem nome abreviado; o arquivo de saída e seu conteúdo identificam a ferramenta original. No log `Security`, o evento 4672 marca a atribuição de privilégios especiais a um novo logon. Procure o **primeiro evento no dia do ataque**, converta o horário para o formato de 12 horas exigido pela pergunta e evite usar eventos criados pela sua sessão RDP. Se os eventos históricos desaparecerem após uma sessão longa, reinicie a VM para restaurar a imagem da sala.

## Webshell, firewall e DNS

```powershell
Get-ChildItem C:\inetpub\wwwroot -Force
netsh advfirewall firewall show rule name=all
Get-Content C:\Windows\System32\drivers\etc\hosts
```

No diretório web, identifique a extensão dos arquivos de shell enviados pelo invasor. Nas regras de entrada do firewall, procure portas adicionadas manualmente e determine a última abertura solicitada. O arquivo `hosts` mostra tanto bloqueios de serviços de proteção quanto um domínio público redirecionado para o IP externo do invasor: esse par resolve as perguntas de C2 e de envenenamento de DNS. Compare o domínio com as outras entradas antes de responder.

## Verificação

Envie as respostas uma por vez na sala e espere a confirmação **Correct Answer**. A sala foi concluída quando as 16 respostas foram aceitas. Encerre a VM do laboratório ao final.

## Respostas por evidência

### Pergunta 1 - Versão e ano do Windows

Execute `systeminfo | findstr /i "OS Name OS Version"`. Use o nome do produto e o ano exibidos pela própria instalação, não o ano de lançamento de outra edição.

Resposta: `Win...`

### Pergunta 2 - Último usuário a entrar

Leia `LastLoggedOnUser` em `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Authentication\LogonUI`. Essa chave registra a conta da interface de logon, distinta da última sessão de John.

Resposta: `Adm...`

### Pergunta 3 - Último login de John

Execute `net user John` e leia **Last logon**. Transcreva data e hora no formato aceito pela sala, mantendo AM/PM se mostrado.

Resposta: `03/...`

### Pergunta 4 - IP no início do sistema

Consulte `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run`. Na entrada suspeita de inicialização, extraia o IP interno do comando; não use o IP externo de C2 do arquivo hosts.

Resposta: `10....`

### Pergunta 5 - Outras contas administrativas, ordem alfabética

Liste os membros do grupo local Administrators, por exemplo `Get-LocalGroupMember -Group Administrators`. Exclua a conta administrativa padrão e identifique o par suspeito; ordene os nomes alfabeticamente.

Resposta: `Gue...`

### Pergunta 6 - Tarefa agendada maliciosa

Execute `schtasks /query /fo LIST /v`. Ache a tarefa de nome aparentemente ligado a manutenção, verifique sua ação e usuário de execução e copie o nome exato da tarefa.

Resposta: `Cle...`

### Pergunta 7 - Arquivo executado diariamente

Para a tarefa maliciosa identificada, execute `schtasks /query /tn "<TAREFA>" /fo LIST /v`. Na linha **Task To Run**, separe apenas o nome do script/arquivo acionado diariamente.

Resposta: `nc....`

### Pergunta 8 - Porta de escuta

No mesmo comando da tarefa agendada, leia o argumento de porta passado ao listener. Confirme que é a porta de escuta, não uma porta de saída do firewall.

Resposta: `1...`

### Pergunta 9 - Último login de Jenny

Execute `net user Jenny` e leia o campo **Last logon**. Se não houver data, use exatamente a indicação de que nunca houve login.

Resposta: `Nev...`

### Pergunta 10 - Data do comprometimento

Ordene arquivos em `C:\TMP` por `LastWriteTime`, depois compare com alterações das contas e início da tarefa agendada. Use o primeiro dia coerente da cadeia de intrusão.

Resposta: `03/...`

### Pergunta 11 - Primeiro evento de privilégios especiais

Consulte `wevtutil qe Security /q:"*[System[(EventID=4672)]]" /rd:false /f:text`. Localize o primeiro evento **no dia do ataque** e converta seu horário ao formato de 12 horas solicitado. Ignore eventos gerados por seu RDP.

Resposta: `03/...`

### Pergunta 12 - Ferramenta para obter senhas

Abra `C:\TMP\mim-out.txt` e relacione cabeçalho e saída com o executável abreviado encontrado na pasta. Identifique o nome original da ferramenta de extração de credenciais.

Resposta: `Mim...`

### Pergunta 13 - IP externo de C2

Leia `C:\Windows\System32\drivers\etc\hosts`. Localize o domínio público redirecionado ao endereço externo do invasor; diferencie esse IP daquele da chave Run.

Resposta: `76....`

### Pergunta 14 - Extensão do shell enviado

Liste `C:\inetpub\wwwroot` com `Get-ChildItem -Force` e examine os arquivos de shell adicionados. Copie apenas a extensão do arquivo.

Resposta: `....`

### Pergunta 15 - Última porta aberta

Execute `netsh advfirewall firewall show rule name=all`. Entre as regras de entrada criadas manualmente, identifique a abertura mais recente e leia a porta local.

Resposta: `1...`

### Pergunta 16 - Site alvo de DNS poisoning

No mesmo arquivo `hosts`, identifique o domínio conhecido apontado ao IP do invasor. Copie o nome do site, não o IP ou domínios de bloqueio de antivírus.

Resposta: `goo...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.