# Investigating Windows 2.0

Guia da sala [Investigating Windows 2.0](https://tryhackme.com/room/investigatingwindows2). Inicie somente a Lab Machine. Use a Kali local conectada à VPN para RDP, ou a área de trabalho remota embutida na página. O desafio pede a reconstrução de persistência, atividade de processos, resultados do Loki e uma regra YARA. Registre as respostas a partir da sua instância; os valores finais não constam neste guia.

## 1. Registro, tarefas e WMI

Comece pelas tarefas agendadas e compare seus comandos com os valores de inicialização do usuário:

```powershell
schtasks /query /fo LIST /v
reg query "HKCU\Environment"
reg query "HKLM\Software\Microsoft\Windows\CurrentVersion\Run"
```

Procure um comando repetido nos dois lugares. Para a primeira pergunta, o formulário espera o **caminho completo da chave e do valor**, não somente o nome do valor. Em seguida, examine `C:\Users\Administrator\Desktop\Tools\SysinternalsSuite`. Se uma ferramenta de processos fecha logo após abrir, investigue assinaturas WMI que reagem à criação desse executável:

```powershell
Get-WmiObject -Namespace root\subscription -Class __EventFilter |
  Select-Object Name,Query
Get-WmiObject -Namespace root\subscription -Class <CLASSE_DE_CONSUMER_IDENTIFICADA> |
  Select-Object Name,ScriptingEngine,ScriptText
Get-WmiObject -Namespace root\subscription -Class <CLASSE_DE_VINCULO_IDENTIFICADA> |
  Select-Object Filter,Consumer
```

Liste as classes de consumer disponíveis em `root\subscription` com `Get-WmiObject -List -Namespace root\subscription` e use na consulta acima a que aparece no evento observado. O filtro fornece a consulta WQL literal; o consumer mostra a linguagem, o nome do outro script e o código do beacon. Nesse código, procure comentários de autoria de uma biblioteca de conversão Base64. Os nomes da empresa e seus dois domínios levam ao script de ataque; confirme o arquivo e seu diretório no disco da VM.

## 2. Processos de curta duração

Abra o Process Monitor da suíte Sysinternals e use **Tools → Process Tree** para observar nomes, pais e linhas de comando. Uma captura de alguns minutos mostra processos que aparecem periodicamente. Identifique o nome da operação que marca a criação de processo na coluna **Operation**; ele é uma resposta da sala. Filtre por essa operação e clique duas vezes no primeiro evento; a aba **Event** contém quatro campos pedidos. Compare os horários com suas próprias ações para não confundir a atividade do analista com a do invasor.

Se a interface consumir muitos recursos, capture em segundo plano e exporte para CSV:

```powershell
& 'C:\Users\Administrator\Desktop\Tools\SysinternalsSuite\Procmon64.exe' /AcceptEula /Quiet /Minimized /BackingFile C:\cap.pml /Runtime 300
& 'C:\Users\Administrator\Desktop\Tools\SysinternalsSuite\Procmon64.exe' /OpenLog C:\cap.pml /SaveAs C:\cap.csv
Import-Csv C:\cap.csv | Where-Object { $_.Operation -eq '<OPERACAO_IDENTIFICADA>' } |
  Select-Object -First 30
```

Confira também as operações de disco em busca de um processo incomum. Remova `cap.pml` e `cap.csv` quando terminar.

## 3. Loki e artefatos detectados

O executável está em `Desktop\Tools\loki_0.33.0\loki\loki.exe`. Salve a saída em arquivo para pesquisar os módulos e avisos:

```powershell
& 'C:\Users\Administrator\Desktop\Tools\loki_0.33.0\loki\loki.exe' -p C:\ --noprocscan -l C:\loki.log
Select-String C:\loki.log -Pattern 'MODULE','WARNING','FIRST_BYTES','MATCH','REASON','DESCRIPTION'
```

Observe a ordem exata dos módulos: há mais de uma linha `Init`, portanto identifique **qual módulo vem imediatamente depois** daquela indicada pela pergunta. Nos avisos WMI, anote o segundo filtro e a classe do quarto aviso. Nos alertas de arquivos, associe cada `FIRST_BYTES`, motivo, descrição e regra YARA ao arquivo correspondente. Uma varredura limitada a uma pasta temporária deixa de fora artefatos em outros diretórios; use o disco inteiro para as questões finais. Aguarde até a varredura passar por todos os locais antes de concluir que um binário não foi detectado.

## 4. Completar e testar a regra YARA

Em `Desktop\Tools`, localize a regra `.yar` incompleta. Cada string com `?` representa a forma de um valor que deve ser extraído do binário ausente dos resultados do Loki. Procure candidatos com `strings64.exe` e confira o nome original no cabeçalho PE, se necessário. Substitua os três marcadores por strings literais, preserve `condition: all of them` e teste:

```powershell
$amostra = Join-Path '<DIRETORIO_DA_AMOSTRA>' '<BINARIO>.exe'
& 'C:\Users\Administrator\Desktop\Tools\SysinternalsSuite\strings64.exe' -accepteula $amostra
& 'C:\Users\Administrator\Desktop\Tools\yara-v4.0.4-1544-win64\yara64.exe' C:\copia-da-regra.yar $amostra
```

Para responder, use a grafia e a ordem pedidas no campo da sala. Confirme 100%, encerre a Lab Machine e apague capturas, logs e cópias temporárias. Os caminhos em `C:\` acima são da **VM do laboratório**, não do Windows local.

## Evidência por pergunta### Pergunta 1 - Chave de registro igual à tarefa agendada

Compare a ação de `schtasks /query /fo LIST /v` com os valores de `reg query "HKCU\Environment"`. Envie o caminho completo da chave e do valor que reproduz o comando da tarefa.

Resposta: `HKC...`

### Pergunta 2 - Ferramenta que fecha ao iniciar

Abra a pasta `Desktop\Tools\SysinternalsSuite` e tente a ferramenta de processos. Anote o nome do executável que fecha logo após a abertura; esse comportamento orienta a busca WMI.

Resposta: `pro...`

### Pergunta 3 - Consulta WQL completa

Em `root\subscription`, liste `__EventFilter` e leia a propriedade `Query` do filtro acionado ao iniciar a ferramenta anterior. Copie o WQL literal.

Resposta: `SEL...`

### Pergunta 4 - Linguagem do script

Localize o consumer vinculado ao filtro em `__FilterToConsumerBinding`. Na propriedade `ScriptingEngine` do consumer, leia a linguagem usada pelo script.

Resposta: `VBS...`

### Pergunta 5 - Outro script

No `ScriptText` do mesmo consumer, procure o nome do segundo script chamado pela rotina, sem confundir com o nome do filtro.

Resposta: `Lau...`

### Pergunta 6 - Empresa no script

No texto do consumer, localize os comentários da biblioteca de conversão Base64. O aviso de autoria fornece o nome da empresa.

Resposta: `Mot...`

### Pergunta 7 - Dois sites da empresa

No mesmo bloco de autoria da biblioteca, transcreva os dois URLs de sites da empresa na ordem em que aparecem.

Resposta: `htt...`

### Pergunta 8 - Script de ataque encontrado

Com os nomes extraídos do consumer, pesquise o disco da VM pelo script de ataque em PowerShell. Use `Get-ChildItem C:\ -Recurse -Filter "*.ps1" -ErrorAction SilentlyContinue` e confirme o conteúdo.

Resposta: `WMI...`

### Pergunta 9 - Diretório local do arquivo

No resultado da busca anterior, separe apenas o diretório pai do script, sem seu nome de arquivo.

Resposta: `C:\...`

### Pergunta 10 - Dois processos de curta duração

No Procmon, abra **Tools → Process Tree** e observe processos breves durante alguns minutos. Anote os dois nomes que aparecem periodicamente e correlacione horários.

Resposta: `mim...`

### Pergunta 11 - Processo pai

Na árvore de processos do Procmon, selecione um dos processos breves e leia seu pai na hierarquia ou em **Parent PID**; confirme a associação com a mesma janela temporal.

Resposta: `svc...`

### Pergunta 12 - Primeira operação

Filtre os eventos do Procmon ligados à criação dos processos breves. O texto da coluna **Operation** no primeiro evento é a resposta.

Resposta: `Pro...`

### Pergunta 13 - Quatro dados na guia Event

Clique duas vezes no primeiro evento de criação de processo. Na guia **Event**, copie os quatro nomes de campos solicitados, na ordem apresentada.

Resposta: `Par...`

### Pergunta 14 - Processo incomum nas operações de disco

No Procmon, isole operações de disco e procure a linha sem processo atribuível. Copie exatamente o valor exibido na coluna **Process Name**.

Resposta: `No ...`

### Pergunta 15 - Módulo depois de Init

No log `C:\loki.log`, procure a sequência de linhas `MODULE`. Depois do `Init` apontado na pergunta, leia o nome do módulo imediatamente seguinte.

Resposta: `WMI...`

### Pergunta 16 - EventFilter do segundo aviso

No `loki.log`, filtre `WARNING` de WMI. Conte as ocorrências e leia o nome de `EventFilter` no segundo aviso.

Resposta: `Pro...`

### Pergunta 17 - Classe do quarto aviso

Na mesma sequência de avisos WMI, abra o quarto e leia a classe CIM/WMI mencionada. Preserve os dois sublinhados iniciais.

Resposta: `__F...`

### Pergunta 18 - Binário com os FIRST_BYTES indicados

Filtre `FIRST_BYTES` no log completo do Loki e associe a assinatura indicada pela pergunta ao caminho de arquivo. Copie o basename do binário.

Resposta: `nbt...`

### Pergunta 19 - Descrição da primeira razão

Na primeira detecção `REASON` do arquivo pertinente, leia o campo `DESCRIPTION` adjacente. Não use uma descrição de outro alerta.

Resposta: `Kno...`

### Pergunta 20 - Binário APT Cloaked

Procure no `loki.log` a descrição `APT Cloaked` e siga o mesmo bloco até `FILE`; o nome do binário desse bloco responde.

Resposta: `p.e...`

### Pergunta 21 - Correspondências str1 e str2

Busque `str1` e `str2` nos blocos de correspondência de regras. Leia o executável e o nome da ferramenta identificada, mantendo ordem e pontuação.

Resposta: `pse...`

### Pergunta 22 - Alerta associado a somethingwindows.dmp

Filtre `somethingwindows.dmp` no log e leia o alerta associado no mesmo bloco. Anote o nome de arquivo do script que disparou a indicação.

Resposta: `sch...`

### Pergunta 23 - Binário cifrado semelhante a trojan

Examine o alerta sobre binário cifrado semelhante a trojan. No mesmo bloco, leia o basename do executável, sem inferir pela descrição geral.

Resposta: `xCm...`

### Pergunta 24 - Caminho do falso processo Windows

Para o falso processo Windows, filtre o nome do processo no log e confira a pasta inusual onde foi encontrado. Copie seu caminho completo.

Resposta: `C:\...`

### Pergunta 25 - Caminho do processo legítimo

Compare com a instalação real do sistema e com a linha do processo legítimo no log. Copie o caminho completo do executável autêntico.

Resposta: `C:\...`

### Pergunta 26 - Descrição da primeira razão

No primeiro `REASON` ligado ao processo falso, leia `DESCRIPTION`. Essa razão descreve execução fora do local esperado.

Resposta: `Stu...`

### Pergunta 27 - Hacktool na mesma pasta

No diretório do processo falso, liste os arquivos adjacentes e identifique o arquivo de ferramenta ofensiva citado pelo Loki.

Resposta: `en-...`

### Pergunta 28 - Regra YARA

Entre as detecções do Loki, leia o campo de nome da regra YARA que marca o artefato. Confirme no arquivo `.yar` em `Desktop\Tools`.

Resposta: `CAC...`

### Pergunta 29 - Binário ausente dos resultados Loki

Compare os arquivos do diretório com a lista de resultados do Loki. O binário ausente é aquele que a regra YARA incompleta deveria detectar; confirme nome e conteúdo com `strings64.exe`.

Resposta: `mim...`

### Pergunta 30 - Três strings da regra YARA

Abra a regra `.yar` incompleta e use `strings64.exe` no binário ausente. Substitua os três marcadores pelas strings observadas na amostra, preserve `condition: all of them` e teste com `yara64.exe`. Envie as strings na ordem da regra.

Resposta: `mk....`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.