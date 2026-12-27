# Diskrupt

Sala: [Diskrupt](https://tryhackme.com/room/diskrupt) · Challenge · Hard

## Preparação

A Lab Machine Windows contém `challenge.001` na pasta **Evidence** do desktop, além de FTK Imager, editor hexadecimal, Autopsy e ferramentas de Eric Zimmerman. Inicie somente essa Lab Machine. Faça uma cópia da imagem antes de alterar bytes; todas as respostas devem vir da imagem ou de artefatos extraídos dela.

## Resolução

### Tarefa 1, pergunta 1 - What are the corrupted bytes in the boot sector that caused the disk to be damaged?

Abra `challenge.001` no editor hexadecimal e vá aos offsets `0x1FE` e `0x1FF` do MBR. Anote os dois bytes que estão ali **antes** de qualquer correção. Numa cópia da imagem, substitua-os pela assinatura MBR válida `55 AA` para permitir a análise das partições; a resposta, porém, são os bytes originais corrompidos.

Resposta: `A...`

### Tarefa 1, pergunta 2 - What are the bytes representing the total sector of the second partition? (Little Endian)

Na cópia corrigida, examine a tabela de partições em `0x1BE`. Cada entrada tem 16 bytes; a segunda começa em `0x1CE` e seu total de setores ocupa `0x1DA` a `0x1DD`. Leia esses quatro bytes em little endian e apresente o inteiro como hexadecimal com prefixo `0x` e oito dígitos.

Resposta: `0x0...`

### Tarefa 1, pergunta 3 - What is the size of the first partition in GB? (up to 2 decimals e.g: 15.25)

Leia os quatro bytes de total de setores da primeira entrada do MBR em `0x1CA` a `0x1CD`, interpretando-os em little endian. Converta setores para bytes multiplicando por 512 e depois divida por `2^30`. Apesar de a pergunta dizer GB, a sala usa GiB; arredonde a duas casas.

Resposta: `30....`

### Tarefa 1, pergunta 4 - What is the size of the second partition in GB? (up to 2 decimals e.g: 15.25)

Use o total de setores da segunda entrada obtido na pergunta 2 e aplique `setores × 512 ÷ 2^30`. Formate com duas casas decimais, sem unidade, e confira que o valor bate com o tamanho mostrado pelo FTK Imager.

Resposta: `9...`

### Tarefa 1, pergunta 5 - In the NTFS partition, when was the text file related to the password created on the system?

Adicione a imagem corrigida ao Autopsy, selecione o volume NTFS e exporte `$MFT` da raiz pelo FTK Imager. Processe-o com `MFTECmd.exe -f 'C:\caminho\Evidence\$MFT' --csv 'C:\caminho\Evidence' --csvf MFT.csv`. No Timeline Explorer, filtre arquivos `.txt` relacionados a senha, identifique o registro correto e copie seu horário **Created** no formato da pergunta.

Resposta: `202...`

### Tarefa 1, pergunta 6 - What is the full name of the sensitive pdf document accessed on this disk?

No FTK Imager ou Autopsy, abra a partição FAT32 da imagem corrigida e inclua arquivos excluídos. Procure o documento PDF sensível e copie o nome completo, com extensão, em vez de um atalho do volume NTFS.

Resposta: `Qua...`

### Tarefa 1, pergunta 7 - When this file was first found on this disk?

O horário do PDF na FAT32 pode ter sido alterado. No CSV do `$MFT` do volume NTFS, pesquise um atalho `.lnk` com o título do PDF da pergunta 6. Leia o primeiro horário registrado para esse atalho e use-o como evidência de quando o arquivo apareceu no disco.

Resposta: `202...`

### Tarefa 1, pergunta 8 - What is the entry number of the directory in the Journal that was created and then deleted for exfiltration purposes on the disk?

Exporte `\$Extend\$UsnJrnl\$J` do NTFS e processe com `MFTECmd.exe -f 'C:\caminho\Evidence\$J' --csv 'C:\caminho\Evidence' --csvf J.csv`. No Timeline Explorer, filtre registros de diretórios com criação e exclusão no período de exfiltração. Correlacione o diretório com o ZIP removido e copie o **Entry Number do diretório**, não o número da entrada do arquivo filho.

Resposta: `163...`

### Tarefa 1, pergunta 9 - What is the starting offset of the first zip file found after the offset 4E7B00000?

No editor hexadecimal, vá a `0x4E7B00000` e procure para a frente a assinatura ZIP `50 4B 03 04`. Anote o offset do primeiro cabeçalho local encontrado depois do ponto indicado, preservando a base hexadecimal exigida pela sala.

Resposta: `4E7...`

### Tarefa 1, pergunta 10 - What is the ending offset of the zip file?

A partir do início da pergunta 9, procure o marcador de fim do diretório central `50 4B 05 06` correspondente ao mesmo ZIP. Leia o comprimento do comentário do registro, avance pelos bytes restantes e anote o offset do **último byte incluído**. Confira a seleção do início ao fim, ambos inclusivos, antes de exportar.

Resposta: `4E7...`

### Tarefa 1, pergunta 11 - What is the flag hidden within the file inside the zip file?

Copie os bytes entre os dois offsets para um novo `.zip`, abra-o no 7-Zip e leia o arquivo de texto interno. Envie o token inteiro exatamente como aparece, incluindo seu prefixo e pontuação; apenas o trecho entre chaves não satisfaz a pergunta.

Resposta: `FLA...`

### Tarefa 1, pergunta 12 - In the FAT32 partition, a tool related to the disk wiping was installed and then deleted. Can you find the name of that executable?

Volte à raiz da partição FAT32 no FTK Imager e habilite a visualização de arquivos excluídos. Filtre executáveis e identifique o utilitário de limpeza de disco removido; copie somente o nome do `.exe`. Confirme as 12 respostas e encerre a Lab Machine.

Resposta: `dis...`

## Arquivos auxiliares

Todos os procedimentos usam as ferramentas instaladas na Lab Machine; este guia não precisa de scripts adicionais do repositório.
