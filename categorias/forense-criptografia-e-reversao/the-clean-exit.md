# The Clean Exit

Guia da sala [The Clean Exit](https://tryhackme.com/room/thecleanexit). O caso pede reconstruir o uso de uma unidade removível, tentativas de transferência, movimentação interna e limpeza de vestígios. Inicie apenas a **Lab Machine**. A coleção KAPE está em `C:\Users\DFIRUser\Kape-Collection\WKS-07\C`; as ferramentas de perícia estão em `C:\Users\DFIRUser\DFIR Tools`. Use os horários do mesmo fuso ao correlacionar os artefatos. Encerre a Lab Machine ao terminar.

## Tarefa 1, pergunta 1 - I have reviewed the active case briefing and I am ready to begin.

Leia o briefing no TSS Operations Hub e confirme o início da investigação. Esta pergunta não exige texto.

Resposta: sem entrada; clique em **Check**.

## Tarefa 2, pergunta 1 - A storage device was connected to Turner's workstation on the day of the incident. What is its serial number?

Abra `Windows\System32\winevt\logs\Microsoft-Windows-Partition%4Diagnostic.evtx` da coleção KAPE. Filtre o evento **1006** no dia do incidente. O disco externo usa barramento USB; leia o campo `ParentId` no XML do evento. O último componente do identificador `USB\VID_...\...` é o serial pedido. O campo `SerialNumber` do disco representa outra camada do dispositivo e pode ter valor diferente.

```powershell
$root = 'C:\Users\DFIRUser\Kape-Collection\WKS-07\C'
$log = "$root\Windows\System32\winevt\logs\Microsoft-Windows-Partition%4Diagnostic.evtx"
Get-WinEvent -Path $log | Where-Object Id -eq 1006 |
  ForEach-Object { [xml]$eventXml = $_.ToXml(); $eventXml.Event.EventData.Data } |
  Where-Object Name -in 'ParentId','SerialNumber','BusType'
```

Resposta: `MSF...`

## Tarefa 2, pergunta 2 - What was the name of the storage device Turner connected with the workstation?

Carregue a hive `Windows\System32\config\SOFTWARE` no **Registry Explorer**. Vá a `Microsoft\Windows Search\VolumeInfoCache\E:` e leia `VolumeLabel`. A letra `E:` corresponde ao dispositivo USB identificado nos eventos de partição; use o rótulo exibido ao usuário, não o modelo do adaptador USB.

Resposta: `PER...`

## Tarefa 2, pergunta 3 - An executable was run on Turner's workstation on the same day. Its name clearly reflects the intent behind running it. What is its name?

Carregue a hive `SYSTEM` e examine `ControlSet001\Services\bam\State\UserSettings`. No SID de `aturner`, procure a execução de um programa no volume removível, em `\Device\HarddiskVolume7\Tools\`. O nome do executável no fim do caminho é a resposta. O histórico `UserAssist` de `Users\aturner\NTUSER.DAT` pode confirmar a execução pela interface gráfica.

Resposta: `exf...`

## Tarefa 2, pergunta 4 - The first attempt failed. Turner then used a Windows-native background transfer mechanism to try again. What domain was he targeting?

Analise `Windows\System32\winevt\logs\Microsoft-Windows-Bits-Client%4Operational.evtx`. Procure o trabalho BITS criado por `aturner` e examine `RemoteName` ou `url` no XML. Separe somente o domínio do URL de envio.

```powershell
$log = "$root\Windows\System32\winevt\logs\Microsoft-Windows-Bits-Client%4Operational.evtx"
Get-WinEvent -Path $log |
  Where-Object { $_.ToXml() -match 'FinanceDocs' } |
  ForEach-Object { $_.TimeCreated; $_.ToXml() }
```

Resposta: `evi...`

## Tarefa 2, pergunta 5 - What was the name of the archive Turner prepared to send to that domain?

No mesmo evento BITS, leia o último componente de `RemoteName`; compare com `LocalName` para confirmar que se trata do arquivo compactado local. Registre somente o nome, com a extensão.

Resposta: `Fin...`

## Tarefa 2, pergunta 6 - Both direct transfer attempts from the workstation failed. Turner then accessed another internal system before moving the data. What is the name of that system?

Carregue `Users\aturner\NTUSER.DAT` no Registry Explorer. Em `Software\Microsoft\Terminal Server Client\Default`, leia `MRU0`, o destino digitado no cliente RDP. Correlacione com a execução de `mstsc.exe` no BAM.

Resposta: `GTM...`

## Tarefa 2, pergunta 7 - The client reported that vendor contracts are missing. Turner browsed the finance directory locally before removing it. What was the name of the folder containing those contracts?

Abra `Users\aturner\AppData\Local\Microsoft\Windows\UsrClass.dat` no **ShellBags Explorer**. Expanda a navegação do volume local até `FinanceDocs\Archive`. ShellBags registra pastas visitadas mesmo depois da exclusão; leia a pasta de contratos abaixo de `Archive`.

Resposta: `Ven...`

## Tarefa 2, pergunta 8 - What was the last interaction time of that restricted folder that Turner accessed? (Format: HH:MM:SS)

Ainda no ShellBags Explorer, selecione a pasta da pergunta anterior e leia **Last Interacted**. Confira o horário com a última modificação da chave `...\Shell\BagMRU` correspondente em `UsrClass.dat`. Use `HH:MM:SS`, sem data nem frações de segundo.

Resposta: `18:...`

## Tarefa 2, pergunta 9 - Turner successfully moved the archive to the internal system he accessed. What was the full path of the location he copied it to?

Procure o caminho UNC do compartilhamento interno nos rastros de SMB e ShellBags. Uma confirmação adicional está em `ProgramData\Microsoft\Windows Defender\Support\MpWppTracing-*.bin`: ao extrair cadeias UTF-16LE, a trilha `\Device\Mup\;LanmanRedirector\...` mostra o endereço, o compartilhamento oculto e o nome do arquivo. A resposta da sala termina no **compartilhamento**, sem acrescentar o nome do ZIP.

```bash
strings -el MpWppTracing-*.bin | grep -F 'Staging$'
```

Resposta: `\\1...`

## Tarefa 2, pergunta 10 - Turner deleted several files to cover his tracks. When was the firewall log deleted? (Format: HH:MM:SS AM/PM)

Em `Windows\System32\winevt\logs\System.evtx`, filtre o **Event ID 104** e confira no XML que `Channel` é `Microsoft-Windows-Windows Firewall With Advanced Security/Firewall` e `SubjectUserName` é `aturner`. Esse evento mostra o log **limpo/truncado**; o diário USN pode confirmar a alteração do arquivo. Converta o horário do evento para o formato de 12 horas solicitado.

```powershell
$log = "$root\Windows\System32\winevt\logs\System.evtx"
Get-WinEvent -Path $log | Where-Object {
  $_.Id -eq 104 -and $_.ToXml() -match 'Windows Firewall With Advanced Security/Firewall'
} | Select-Object TimeCreated, Id, Message
```

Resposta: `06:...`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares do repositório.

[Voltar ao índice de forense, criptografia e engenharia reversa](README.md)
