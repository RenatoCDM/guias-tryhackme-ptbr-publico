# DiskFiltration

[Sala na TryHackMe](https://tryhackme.com/room/diskfiltration) · Challenge · Hard

## Preparação

Inicie a Lab Machine Windows e abra o caso já ingerido em `C:\Users\Administrator\Documents\New Folder\Liam's Disk\` no Autopsy. As ferramentas de apoio estão em **Forensic Tools** no desktop. Trabalhe sobre cópias exportadas dos artefatos e confirme caminhos e horários antes de responder.

## Tarefa 1 - Attack Chain

### Tarefa 1, pergunta 1 - Ready for the challenge?

Leia a descrição da cadeia de ataque e inicie a Lab Machine. Esta etapa apenas libera a investigação; não exige digitar uma flag.

Resposta: sem entrada; clique em **Check**.

## Tarefa 2 - The Exfiltration Hunt

### Tarefa 2, pergunta 1 - What is the serial number of the USB device Liam used for exfiltration?

No Autopsy, abra **Results → Extracted Content → USB Device Attached**. Examine a última entrada do dispositivo removível, identifique o campo de serial e descarte o sufixo de instância `&0`.

Resposta: `265...`

### Tarefa 2, pergunta 2 - What is the profile name of the personal hotspot Liam used to evade network-level detection?

Abra o hive `SOFTWARE` da imagem e siga `Microsoft\Windows NT\CurrentVersion\NetworkList\Profiles`. Compare os perfis e leia `ProfileName` da conexão pessoal pertinente ao horário da exfiltração.

Resposta: `Lia...`

### Tarefa 2, pergunta 3 - What is the name of the zip file Liam copied from the USB to the machine for exfiltration instructions?

Em **File Views → File Types → By Extension → Archives**, encontre o ZIP transferido do USB. Confira caminho e horário com o dispositivo identificado; copie o nome completo do arquivo.

Resposta: `Sha...`

### Tarefa 2, pergunta 4 - What is the password for this zip file?

No diretório **Documents** do perfil examinado, abra o texto associado às instruções do ZIP. Use a senha encontrada para testar a extração do arquivo antes de responder.

Resposta: `Qwe...`

### Tarefa 2, pergunta 5 - Who is the author of the PDF file stored in the zip file?

Extraia o PDF do ZIP com a senha anterior e execute `exiftool.exe <ARQUIVO.pdf>`. Leia o campo `Author` do documento, sem confundi-lo com o criador do software.

Resposta: `Hen...`

### Tarefa 2, pergunta 6 - What is the correct extension of the file that has no extension in the zip folder?

Sobre o arquivo sem extensão extraído do ZIP, rode `file` ou `exiftool`. Use o tipo real indicado pela assinatura de bytes para determinar a extensão solicitada.

Resposta: `P...`

### Tarefa 2, pergunta 7 - What are the names of the files Liam searched for inside File Explorer?

Exporte `NTUSER.DAT` do usuário e abra no Registry Explorer. Em `Software\Microsoft\Windows\CurrentVersion\Explorer\WordWheelQuery`, leia os termos das buscas; envie os dois nomes em ordem alfabética, separados por vírgula e espaço.

Resposta: `Fin...`

### Tarefa 2, pergunta 8 - What are the names of the folders that were present on the USB device?

Exporte `UsrClass.dat` do mesmo perfil e abra no ShellBags Explorer. Expanda a unidade removível no painel de árvore, leia os nomes das duas pastas e ordene alfabeticamente. Os ShellBags preservam pastas visitadas mesmo após remoção.

Resposta: `Cri...`

### Tarefa 2, pergunta 9 - When was §file_uploader.exe§ last executed, and how many times?

Exporte o Prefetch de `file_uploader.exe` em `Windows\Prefetch` e execute `PECmd.exe -f <ARQUIVO.pf>`. Leia **Last Run** e **Run Count**; use o formato `YYYY-MM-DD HH:MM:SS, N`.

Resposta: `202...`

### Tarefa 2, pergunta 10 - What hidden flag did Liam receive?

Na pasta extraída do ZIP, examine com `exiftool` o arquivo originalmente sem extensão. Leia o campo de comentário nos metadados, incluindo o prefixo que aparece antes da chave.

Resposta: `FLA...`

### Tarefa 2, pergunta 11 - When did Liam delete §Tax Records.docx§?

Exporte `$UsnJrnl:$J` da partição NTFS e analise com `MFTECmd.exe -f <JOURNAL> --csv <SAIDA> --csvf journal.csv`. No Timeline Explorer, filtre `Tax Records.docx` e o motivo de exclusão; use o horário desse evento.

Resposta: `202...`

### Tarefa 2, pergunta 12 - Which social media site did Liam search for?

Em **Results → Extracted Content → Web History**, filtre as pesquisas e identifique o site de rede social. A resposta é a URL completa, com esquema e barra final.

Resposta: `htt...`

### Tarefa 2, pergunta 13 - What PowerShell command did Liam execute?

Abra `Users\Administrator\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt`. Localize a linha que enumera compartilhamentos e copie-a integralmente, preservando espaços, parâmetros e pipe.

Resposta: `Get...`

## Arquivos auxiliares

Os procedimentos usam ferramentas da Lab Machine; não há script adicional do repositório para esta sala. Encerre a Lab Machine ao terminar.