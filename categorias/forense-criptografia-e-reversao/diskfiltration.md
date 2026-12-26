# DiskFiltration

Sala: [DiskFiltration](https://tryhackme.com/room/diskfiltration) · Challenge · Hard

A sala apresenta um caso Autopsy já ingerido na Lab Machine Windows. Abra `C:\Users\Administrator\Documents\New Folder\Liam's Disk\` no Autopsy. As ferramentas de apoio estão em **Forensic Tools** no desktop. Não é necessário iniciar AttackBox. Confirme a primeira tarefa, **Attack Chain**, sem digitar resposta; as evidências estão na tarefa **The Exfiltration Hunt**.

## 1. Dispositivo USB, rede e arquivos

No Autopsy, abra **Results → Extracted Content → USB Device Attached**. Examine a última entrada associada ao dispositivo removível e copie o número de série, sem o sufixo de instância `&0`, para a pergunta 1. Para a pergunta 2, abra o hive `SOFTWARE` da imagem e siga `Microsoft\Windows NT\CurrentVersion\NetworkList\Profiles`; o valor do nome do perfil identifica o hotspot pessoal.

Em **File Views → File Types → By Extension → Archives**, localize o ZIP transferido do USB. Copie o nome completo para a pergunta 3. O arquivo de texto relacionado à senha fica no diretório **Documents** do perfil examinado; leia seu conteúdo para abrir o ZIP e responder à pergunta 4. Extraia o PDF do ZIP e consulte seus metadados para o autor solicitado na pergunta 5:

```powershell
exiftool.exe 'C:\caminho\para\arquivo.pdf'
```

Há também um arquivo sem extensão dentro do ZIP. Execute `exiftool` ou um identificador de formato sobre ele e use o tipo real na pergunta 6.

## 2. Rastros de navegação no Explorer

Exporte `NTUSER.DAT` do perfil do usuário e abra-o no Registry Explorer. Em `Software\Microsoft\Windows\CurrentVersion\Explorer\WordWheelQuery`, leia as pesquisas feitas no Explorer. Coloque os dois nomes encontrados em ordem alfabética, separados por vírgula e espaço, na pergunta 7.

Para reconstruir as pastas do USB, exporte `UsrClass.dat` do mesmo perfil e abra-o no ShellBags Explorer. Expanda a unidade removível no painel de árvore e copie os nomes das duas pastas, também em ordem alfabética, para a pergunta 8. Os nomes não precisam estar mais presentes no sistema: os ShellBags registram pastas visitadas.

## 3. Execução, flag e exclusão

No volume Windows da imagem, exporte o Prefetch de `file_uploader.exe` em `Windows\Prefetch`. Leia-o com `PECmd` e anote **Last Run** e **Run Count**, no formato `YYYY-MM-DD HH:MM:SS, N`, para a pergunta 9:

```powershell
PECmd.exe -f 'C:\caminho\para\FILE_UPLOADER.EXE-XXXXXXXX.pf'
```

Na pasta extraída do ZIP, examine os metadados do arquivo que originalmente não tinha extensão. Seu campo de comentário contém a flag da pergunta 10. Copie o token integral, inclusive o prefixo anterior à chave.

Para datar a exclusão de `Tax Records.docx`, exporte `$UsnJrnl:$J` da partição NTFS e analise-o com `MFTECmd` e Timeline Explorer. Filtre pelo nome do documento e pelo motivo de exclusão. Use o horário do evento para a pergunta 11:

```powershell
MFTECmd.exe -f 'C:\caminho\para\$J' --csv 'C:\caminho\saida' --csvf journal.csv
```

## 4. Navegador e PowerShell

No Autopsy, examine **Results → Extracted Content → Web History** e encontre a rede social pesquisada. A pergunta 12 requer a URL completa, com esquema e barra final. Por fim, abra o histórico do PowerShell em `Users\Administrator\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt`. Copie a linha de comando que enumera os compartilhamentos para a pergunta 13, preservando espaços, parâmetros e o caractere de pipe. Confirme todas as respostas e encerre a Lab Machine.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Ready for the challenge? | Sem resposta; clique em **Check** |
| 2 | 1 | What is the serial number of the USB device Liam used for exfiltration? | `265...` |
| 2 | 2 | What is the profile name of the personal hotspot Liam used to evade network-level detection? | `Lia...` |
| 2 | 3 | What is the name of the zip file Liam copied from the USB to the machine for exfiltration instructions? | `Sha...zip` |
| 2 | 4 | What is the password for this zip file? | `Qwe...` |
| 2 | 5 | Who is the author of the PDF file stored in the zip file? | `Hen...` |
| 2 | 6 | What is the correct extension of the file that has no extension in the zip folder? | `P...` |
| 2 | 7 | What are the names of the files Liam searched for inside File Explorer? | `Fin..., Rev...` |
| 2 | 8 | What are the names of the folders that were present on the USB device? | `Cri..., Exf...` |
| 2 | 9 | When was `file_uploader.exe` last executed, and how many times? | `202...` |
| 2 | 10 | What hidden flag did Liam receive? | `FLAGT{THM...}` |
| 2 | 11 | When did Liam delete `Tax Records.docx`? | `202...` |
| 2 | 12 | Which social media site did Liam search for? | `htt...` |
| 2 | 13 | What PowerShell command did Liam execute? | `Get...` |

## Arquivos auxiliares

Os procedimentos usam as ferramentas instaladas na Lab Machine; não há script adicional do repositório para esta sala.
