# Diskrupt

Sala: [Diskrupt](https://tryhackme.com/room/diskrupt) · Challenge · Hard

A Lab Machine Windows da sala contém `challenge.001` na pasta **Evidence** do desktop, além de FTK Imager, editor hexadecimal, Autopsy e ferramentas de Eric Zimmerman. Inicie somente essa Lab Machine; a AttackBox não é necessária. Trabalhe em uma cópia da imagem, pois a primeira etapa altera dois bytes para tornar o MBR reconhecível.

## 1. Reparar o MBR e medir as partições

Abra `challenge.001` no editor hexadecimal. O setor MBR ocupa os primeiros 512 bytes, e sua assinatura fica nos offsets `0x1FE` e `0x1FF`. Registre os dois bytes originais para a pergunta 1; numa cópia da imagem, substitua-os pela assinatura válida `55 AA`. Reabra a cópia no FTK Imager para verificar as duas partições.

A tabela de partições começa em `0x1BE` e cada entrada tem 16 bytes. O tamanho em setores fica nos quatro bytes finais de cada entrada:

| Partição | Início da entrada | Bytes do total de setores |
| --- | --- | --- |
| Primeira | `0x1BE` | `0x1CA` a `0x1CD` |
| Segunda | `0x1CE` | `0x1DA` a `0x1DD` |

Leia o DWORD da segunda partição em ordem little endian e compare a representação hexadecimal exibida pelo editor com a solicitada na pergunta 2. Para as perguntas 3 e 4, converta cada total de setores para inteiro e calcule `setores × 512 ÷ 2^30`. Embora a pergunta escreva GB, o valor aceito usa **GiB**, arredondado a duas casas.

## 2. Localizar arquivos e datas no NTFS

Adicione a imagem corrigida ao Autopsy e use a partição NTFS. No FTK Imager, exporte `$MFT` da raiz; no diretório que contém `MFTECmd.exe`, gere um CSV e examine-o no Timeline Explorer:

```powershell
MFTECmd.exe -f 'C:\caminho\Evidence\$MFT' --csv 'C:\caminho\Evidence' --csvf MFT.csv
```

Filtre os `.txt` até encontrar o arquivo relacionado a senha. Copie a data **Created** do registro para a pergunta 5. Para a pergunta 6, procure nos arquivos apagados da partição FAT32 o PDF sensível e copie seu nome completo, com extensão. A data original do arquivo nessa partição pode estar alterada; para a pergunta 7, procure no CSV do NTFS um atalho `.lnk` com o mesmo título e leia quando ele apareceu pela primeira vez.

## 3. Seguir o diário USN

No NTFS, exporte `\$Extend\$UsnJrnl\$J` e analise-o com `MFTECmd`:

```powershell
MFTECmd.exe -f 'C:\caminho\Evidence\$J' --csv 'C:\caminho\Evidence' --csvf J.csv
```

No Timeline Explorer, filtre as entradas de diretório com eventos de criação e exclusão. Correlacione o diretório de exfiltração com registros de ZIP renomeado ou removido e copie o **Entry Number** do diretório para a pergunta 8. Não confunda esse número com o número de entrada do ZIP filho.

## 4. Recuperar o ZIP pelo offset

Volte ao editor hexadecimal e vá ao offset indicado na pergunta 9, `0x4E7B00000`. Procure para a frente a assinatura de arquivo ZIP `50 4B 03 04`; anote o offset do primeiro resultado. Para a pergunta 10, procure o marcador de fim de diretório central `50 4B 05 06` correspondente e avance pelos 18 bytes restantes do registro mínimo. Anote o último byte do ZIP.

Selecione do offset inicial até o final **inclusive**, copie os bytes para um novo arquivo `.zip` e abra-o no 7-Zip. O texto dentro do arquivo contém a resposta da pergunta 11. Copie o token inteiro como aparece, inclusive seu prefixo e pontuação; enviar somente o trecho entre chaves não basta.

Por fim, abra a raiz da partição FAT32 no FTK Imager, incluindo arquivos excluídos. O executável de limpeza de disco apagado fornece o nome pedido na pergunta 12. Confirme as 12 respostas e encerre a Lab Machine.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | What are the corrupted bytes in the boot sector that caused the disk to be damaged? | `AC...` |
| 1 | 2 | What are the bytes representing the total sector of the second partition? (Little Endian) | `0x0...` |
| 1 | 3 | What is the size of the first partition in GB? | `30....` |
| 1 | 4 | What is the size of the second partition in GB? | `9....` |
| 1 | 5 | In the NTFS partition, when was the text file related to the password created on the system? | `202...` |
| 1 | 6 | What is the full name of the sensitive pdf document accessed on this disk? | `Qua...` |
| 1 | 7 | When this file was first found on this disk? | `202...` |
| 1 | 8 | What is the entry number of the directory in the Journal that was created and then deleted for exfiltration purposes on the disk? | `163...` |
| 1 | 9 | What is the starting offset of the first zip file found after the offset 4E7B00000? | `4E7...` |
| 1 | 10 | What is the ending offset of the zip file? | `4E7...` |
| 1 | 11 | What is the flag hidden within the file inside the zip file? | `FLA...` |
| 1 | 12 | In the FAT32 partition, a tool related to the disk wiping was installed and then deleted. Can you find the name of that executable? | `dis...` |

## Arquivos auxiliares

Todos os procedimentos usam as ferramentas instaladas na Lab Machine; este guia não precisa de scripts adicionais do repositório.
