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

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Versão e ano do Windows | `Win...` |
| - | 2 | Último usuário a entrar | `Adm...` |
| - | 3 | Último login de John | `03/...` |
| - | 4 | IP no início do sistema | `10....` |
| - | 5 | Outras contas administrativas, ordem alfabética | `Gue...` |
| - | 6 | Tarefa agendada maliciosa | `Cle...` |
| - | 7 | Arquivo executado diariamente | `nc....` |
| - | 8 | Porta de escuta | `13...` |
| - | 9 | Último login de Jenny | `Nev...` |
| - | 10 | Data do comprometimento | `03/...` |
| - | 11 | Primeiro evento de privilégios especiais | `03/...` |
| - | 12 | Ferramenta para obter senhas | `Mim...` |
| - | 13 | IP externo de C2 | `76....` |
| - | 14 | Extensão do shell enviado | `.j...` |
| - | 15 | Última porta aberta | `13...` |
| - | 16 | Site alvo de DNS poisoning | `goo...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
