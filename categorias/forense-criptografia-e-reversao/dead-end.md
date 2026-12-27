# Dead End?

[Sala na TryHackMe](https://tryhackme.com/room/deadend) · Challenge · Forense de memória e disco Windows

## Preparação

A sala fornece **duas Lab Machines distintas**, uma para cada tarefa. Analise a memória na primeira e encerre-a antes de iniciar a máquina da imagem de disco. Não é necessário iniciar a AttackBox. Preserve os arquivos originais e monte a imagem de disco em modo somente leitura.

Na primeira máquina, a captura está em `~/Desktop/RobertMemdump/memdump.mem` e o Volatility 3 em `~/Desktop/volatility3/vol.py`. A imagem da segunda máquina é `D:\Disk\Robert.dd`. Os exemplos abaixo usam `E:` como letra atribuída pelo FTK Imager; ajuste-a se a sua montagem receber outra letra.

## Tarefa 1 - Memory

### Pergunta 1 - Binário que indica atividade suspeita

Monte a árvore de processos da captura e compare os nomes com os caminhos dos executáveis. Um processo com nome parecido com um componente legítimo do Windows, mas iniciado fora de `C:\Windows\System32`, merece atenção. Use `windows.cmdline` para obter o caminho completo pedido pela pergunta; não responda apenas com o nome do arquivo.

```bash
cd ~/Desktop/volatility3
python3 vol.py -q -f ~/Desktop/RobertMemdump/memdump.mem windows.pstree > /tmp/deadend-pstree.txt
python3 vol.py -q -f ~/Desktop/RobertMemdump/memdump.mem windows.cmdline > /tmp/deadend-cmdline.txt
grep -i -E 'svchost|notepad' /tmp/deadend-{pstree,cmdline}.txt
```

Resposta: `C:\...`

### Pergunta 2 - Arquivo TXT citado pelo processo irmão

Na árvore de processos, identifique outro executável com o **mesmo processo pai** do binário anterior. Procure sua linha em `windows.cmdline` e copie o argumento que aponta para um `.txt`. Se a saída estiver abreviada, examine também o processo e seus arquivos associados com `windows.filescan`.

```bash
python3 vol.py -q -f ~/Desktop/RobertMemdump/memdump.mem windows.filescan | grep -i 'part2.txt'
```

Resposta: `C:\...`

## Tarefa 2 - Disk

Abra **FTK Imager → File → Image Mounting**, selecione `D:\Disk\Robert.dd` e mantenha **Read Only**. Monte como **Physical & Logical**. Confirme que a unidade montada contém `Users`, `Windows` e `Tools` antes de prosseguir. Os comandos abaixo devem ser executados no PowerShell da máquina Windows da tarefa.

### Pergunta 1 - Binário suspeito na imagem de disco

Carregue o hive `SYSTEM` da imagem sob uma chave temporária. O registro BAM lista caminhos de executáveis iniciados por usuário: filtre as entradas por programas fora das pastas usuais do Windows. A entrada suspeita mostra um caminho no formato `\Device\HarddiskVolume1\...`; na resposta, converta o prefixo do volume para `C:\` e mantenha todo o restante do caminho.

```powershell
reg load HKLM\DEADSYS E:\Windows\System32\config\SYSTEM
reg query "HKLM\DEADSYS\ControlSet001\Services\bam\State\UserSettings" /s |
  Select-String 'Autoconnector|HKEY'
```

Resposta: `C:\...`

### Pergunta 2 - Chave de registro que confirma o binário

A entrada do binário aparece como valor dentro da subchave `UserSettings` do BAM. Copie o SID da conta mostrado no caminho da chave. Para responder, use o caminho **original** do hive (`HKEY_LOCAL_MACHINE\SYSTEM\...`), em vez do nome temporário `DEADSYS` usado na montagem.

Resposta: `HKE...`

### Pergunta 3 - Conteúdo de Part2

No disco montado, navegue até `Users\Bobby\Documents\tmp\part2.txt` e leia o texto sem alterar a imagem. Use apenas o conteúdo do arquivo, sem espaços ou quebras de linha adicionais.

```powershell
Get-Content E:\Users\Bobby\Documents\tmp\part2.txt
```

Resposta: `faD...`

### Pergunta 4 - Flag

O outro fragmento está no hive `SOFTWARE`, no valor padrão da chave `Classes\svcnotes\fl.ag`. Carregue esse hive, leia o fragmento, concatene **Part1 + Part2** nessa ordem e decodifique a sequência como Base64. O código deixa os valores de fora do guia e os solicita da própria imagem.

```powershell
reg load HKLM\DEADSOFT E:\Windows\System32\config\SOFTWARE
reg query "HKLM\DEADSOFT\Classes\svcnotes\fl.ag" /ve
$part1 = Read-Host 'Part1 (valor padrao do registro)'
$part2 = (Get-Content E:\Users\Bobby\Documents\tmp\part2.txt -Raw).Trim()
[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($part1 + $part2))
reg unload HKLM\DEADSOFT
reg unload HKLM\DEADSYS
```

Resposta: `THM{6l4...}`

## Arquivos auxiliares

Este guia não exige arquivos auxiliares. Os comandos usam somente Volatility 3, FTK Imager e PowerShell disponíveis nas Lab Machines. Encerre a máquina de disco depois de confirmar as respostas.
