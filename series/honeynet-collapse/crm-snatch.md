# CRM Snatch

[Abrir a sala no TryHackMe](https://tryhackme.com/room/crmsnatch)

Nesta etapa do Honeynet Collapse, a evidência é uma imagem E01 do servidor de CRM. Inicie a Lab Machine e abra a sessão RDP com as credenciais mostradas na tarefa. Na área de trabalho da VM, localize `Image\CRM-Snatch-01.E01` e `EZTools`. O objetivo é reconstruir o acesso remoto, a sessão PowerShell e a exfiltração usando vestígios do disco.

## Preparar a imagem

Abra o FTK Imager, escolha **File > Add Evidence Item > Image File** e selecione `C:\Users\Administrator\Desktop\Image\CRM-Snatch-01.E01`. Na árvore de evidências, expanda **Partition 1 > NONAME [NTFS] > [root]**. Você pode navegar e exportar arquivos diretamente por essa árvore. Se preferir um volume lógico, use **File > Image Mounting** e monte a mesma E01 como somente leitura. Neste guia, `D:` representa a letra atribuída à imagem montada; adapte-a se for diferente.

Preserve a imagem original. Exporte apenas os artefatos necessários para a área de trabalho da VM antes de processá-los com as EZTools.

## 1. Identificar a conta do acesso remoto

Abra `Windows\System32\winevt\Logs\Security.evtx` da imagem no Visualizador de Eventos ou extraia os eventos com `EvtxECmd.exe`. Filtre eventos **4624** com `LogonType=10`, que representam logon remoto interativo. No registro correspondente ao ataque, leia `TargetUserName` e `TargetDomainName`. Confira o perfil associado em `Users` na imagem. Use apenas o nome da conta no campo da sala.

```powershell
& "C:\Users\Administrator\Desktop\EZTools\EvtxECmd\EvtxECmd.exe" `
  -f "D:\Windows\System32\winevt\Logs\Security.evtx" `
  --csv "C:\Users\Administrator\Desktop\evtx-out"
```

Se o executável estiver em outra subpasta de `EZTools`, ajuste seu caminho. No CSV gerado, procure `EventId` 4624 e `LogonType` 10; uma busca pelo nome do perfil também ajuda a distinguir logons do sistema.

## 2. Medir a duração do PowerShell

Exporte `Users\<PERFIL>\NTUSER.DAT` da imagem. A chave `Software\Microsoft\Windows\CurrentVersion\Explorer\UserAssist` registra o tempo de foco de aplicativos interativos. Abra o hive com `Registry Explorer` ou processe-o com `RECmd`, ambos disponíveis entre as EZTools, e localize a entrada de `powershell.exe`. Leia o **Focus Time**. Converta minutos e segundos em segundos: `minutos * 60 + segundos`. Não use o tempo de execução total de um processo diferente.

```powershell
$minutos = <MINUTOS_DO_FOCUS_TIME>
$segundos = <SEGUNDOS_DO_FOCUS_TIME>
$minutos * 60 + $segundos
```

## 3. Correlacionar o C2

Na imagem, abra `Users\<PERFIL>\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt`. O histórico registra comandos de reconhecimento, download de ferramentas e preparação de arquivos. Busque comandos `Invoke-WebRequest`, `curl`, `rclone` e referências ao diretório de sincronização.

Em seguida, extraia `Microsoft-Windows-Sysmon%4Operational.evtx` e filtre **Event ID 3** (conexão de rede). Correlacione `ProcessGuid` ou `ProcessId` do PowerShell com o endereço em `DestinationIp`. Isso ajuda a separar o destino externo de endereços internos citados no histórico.

```powershell
Select-String -Path .\ConsoleHost_history.txt `
  -Pattern 'Invoke-WebRequest|curl|rclone|sync|7z'
```

## 4. Reconhecer a ferramenta de exfiltração

No histórico PowerShell e em `ProgramData\sync`, identifique o executável usado para transferir dados a armazenamento remoto. Compare o nome que o atacante atribuiu ao arquivo com seus parâmetros de linha de comando e com a sintaxe da configuração. Um executável renomeado pode esconder a ferramenta original; os subcomandos e o arquivo `.conf` fornecem a identificação mais confiável.

## 5. Encontrar a senha ofuscada da conta Mega

Na árvore do FTK, navegue até `ProgramData\sync\mega.conf` e exporte o arquivo. Abra-o como texto. Localize a seção da conexão Mega e leia o valor exato de `pass`. A pergunta solicita a representação **ofuscada** gravada pelo utilitário, portanto não a decodifique nem substitua pela senha original. Preserve maiúsculas, minúsculas, hífen e demais caracteres ao responder.

```powershell
Get-Content .\mega.conf
```

## 6. Confirmar o dado exfiltrado

Navegue até `Exfil_Temp\CRM-Exports\Users_export.csv` na imagem e exporte o CSV. Busque o registro de Lucas, confira a coluna de e-mail e use o endereço completo encontrado na evidência. Essa checagem liga a preparação da ferramenta ao conteúdo que saiu do CRM.

```powershell
Import-Csv .\Users_export.csv | Where-Object {
  ($_ | Out-String) -match 'Lucas'
} | Format-List *
```

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Which domain account was used to initiate the remote session onto the host? | `mat...` |
| 1 | 2 | For how many seconds did the attacker maintain their PowerShell session active? | `34...` |
| 1 | 3 | What was the attacker’s C2 IP address used for staging and exfiltration? | `167...` |
| 1 | 4 | Which well-known tool was used to exfiltrate the collected data? | `Rcl...` |
| 1 | 5 | What is the obscured password to the attacker-controlled Mega? | `yWK...` |
| 1 | 6 | What is Lucas’s email address found in the exfiltrated data? | `luc...` |

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar à série Honeynet Collapse](README.md)
