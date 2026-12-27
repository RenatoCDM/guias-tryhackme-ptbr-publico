# The Silverline Disclosure

Guia da sala [The Silverline Disclosure](https://tryhackme.com/room/thesilverlinedisclosure). O objetivo é reconstruir uma exfiltração a partir de artefatos KAPE, inclusive vestígios apagados pelo usuário. Use a Lab Machine da sala e a Kali local conectada à VPN; a AttackBox não é necessária.

## Preparação

No **TSS Operations Hub**, leia o caso, anote o usuário investigado e a pasta fora da atribuição dele. Inicie apenas a Lab Machine. O pacote KAPE está na área de trabalho da estação forense; copie-o pela conexão RDP indicada na sala ou, se o compartilhamento SMB estiver disponível, pela Kali:

```bash
smbclient //<IP>/C -U '<USUARIO>%<SENHA>' \
  -c 'get Users/<USUARIO>/Desktop/<PACOTE>.zip <PACOTE>.zip'
unzip <PACOTE>.zip -d evidence
```

Preserve o ZIP original. Os artefatos incluem `$MFT`, `$Extend/$J`, `NTUSER.DAT`, `UsrClass.dat`, listas de salto, histórico e cookies do Chrome e arquivos da Lixeira. Trate os horários das hives, do USN e do Chrome como UTC; confira o fuso da ferramenta antes de comparar eventos.

## Resolução

### Tarefa 1, pergunta 1 - I have reviewed the case briefing and am ready to begin the investigation!

Abra o **Active Case** no TSS Operations Hub, confira usuário, período e objetivo da investigação e localize o pacote KAPE. Esta pergunta apenas confirma a leitura.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 1 - When did j.mercer access the off-limits directory, in UTC? (Answer format: YYYY-MM-DD HH:MM:SS)

Carregue o `UsrClass.dat` de `j.mercer` no ShellBags Explorer ou Registry Explorer. Em `Local Settings\Software\Microsoft\Windows\Shell\BagMRU`, siga a árvore até a pasta restrita mencionada no caso; decodifique os nomes binários em UTF-16LE se necessário. Compare o horário de acesso do item com os `LastWrite` das chaves pai e filha e com o período das listas de salto. Anote o horário do acesso à pasta, não o de simples navegação no diretório pai, em UTC e com segundos.

Resposta: `202...`

### Tarefa 2, pergunta 2 - What is the first file j.mercer accessed outside his job scope?

Processe `*.automaticDestinations-ms` e `*.customDestinations-ms` em `C\Users\j.mercer\AppData\Roaming\Microsoft\Windows\Recent` com JLECmd ou ferramenta equivalente. Exporte CSV, filtre os caminhos da pasta restrita e ordene pelo primeiro acesso. O nome do primeiro documento dessa sequência, com extensão, é a resposta.

```powershell
.\JLECmd.exe -d '<PASTA_RECENT>' --csv '<PASTA_SAIDA>'
```

Resposta: `Tal...`

### Tarefa 2, pergunta 3 - What is the name of the archive that j.mercer created to store sensitive company data?

Carregue `NTUSER.DAT` do usuário no Registry Explorer. Abra `Software\7-Zip\Compression` e leia o valor `ArcHistory`, que registra os nomes dos arquivos compactados. Cruze o nome associado ao incidente com o diário `$Extend/$J` para confirmar a criação naquela data; envie somente o nome do arquivo `.7z`.

Resposta: `Q3_...`

### Tarefa 2, pergunta 4 - In which directory did j.mercer stage the archive? (Answer format: C:\Path\To\Directory)

Pesquise o nome do arquivo da pergunta anterior no CSV das listas de salto e no diário USN. O `TargetPath` ou o caminho de criação mostra onde o arquivo foi preparado. Remova o nome do arquivo e mantenha o diretório completo com letra de unidade.

Resposta: `C:\...`

### Tarefa 2, pergunta 5 - What is the last Google search that j.mercer performed on the day of the incident?

Abra o banco `History` do Chrome como SQLite e junte `visits` a `urls`. Converta `visit_time`, filtre a data do incidente e ordene cronologicamente as URLs de busca do Google. Decodifique o parâmetro `q` da última busca e preserve as palavras e os espaços.

```sql
SELECT datetime(v.visit_time/1000000-11644473600,'unixepoch') AS utc,
       u.url, u.title
FROM visits v JOIN urls u ON u.id=v.url
WHERE u.url LIKE '%google%'
ORDER BY v.visit_time;
```

Resposta: `how...`

### Tarefa 2, pergunta 6 - Locate the web-based file transfer service j.mercer used. When was the transfer sent, in UTC? (Answer format: YYYY-MM-DD HH:MM:SS)

No histórico do Chrome, identifique o serviço visitado após a busca anterior. Abra `Network/Cookies`, filtre o domínio desse serviço e procure o cookie `wt_sent`. O campo `creation_utc` marca o envio; converta seus microssegundos desde 1601 com `datetime(creation_utc/1000000-11644473600,'unixepoch')`. Use esse horário, não o da primeira visita à página.

Resposta: `202...`

### Tarefa 2, pergunta 7 - What was the last search term that j.mercer queried in File Explorer?

Em `NTUSER.DAT`, abra `Software\Microsoft\Windows\CurrentVersion\Explorer\WordWheelQuery`. Interprete `MRUListEx` como uma lista de inteiros de 32 bits; o primeiro índice aponta para a pesquisa mais recente. Decodifique o valor correspondente em UTF-16LE e copie somente o termo pesquisado.

Resposta: `sig...`

### Tarefa 2, pergunta 8 - At what time did j.mercer clear his Recent Items list, in UTC? (Answer format: YYYY-MM-DD HH:MM:SS)

Processe `$Extend/$J` com MFTECmd ou outro analisador USN e filtre exclusões de atalhos na pasta `Recent` de `j.mercer`. Compare o conjunto de exclusões com `ComDlg32` e a sequência de listas de salto para distinguir a limpeza deliberada de uma exclusão isolada. Registre o segundo do evento de limpeza em UTC.

Resposta: `202...`

### Tarefa 2, pergunta 9 - Recover the exfiltrated archive. What is its size in bytes?

Procure na Lixeira o arquivo `$I` cujo caminho original menciona o arquivo `.7z` identificado. O `$R` com o mesmo sufixo guarda os bytes do arquivo recuperável. Meça o tamanho do `$R` em bytes, sem incluir o arquivo de metadados `$I`:

```bash
find evidence/C -name '$R*.7z' -printf '%p %s bytes\n'
```

Resposta: `279...`

### Tarefa 2, pergunta 10 - Recover the exfiltrated files. Who is identified as Silverline's primary competitor on the Talon program?

Extraia o `$R` correspondente ao arquivo compactado e liste seu conteúdo antes de abrir os documentos. Pesquise nos arquivos recuperados as menções ao programa Talon e ao concorrente principal; para PDFs, use `pdftotext` ou o visualizador da estação forense. Envie o nome da empresa citado no documento, não o nome do arquivo.

```bash
7z l '<CAMINHO_DO_ARQUIVO_RECUPERADO>'
7z x '<CAMINHO_DO_ARQUIVO_RECUPERADO>' -orecovered
```

Resposta: `Hal...`

Confirme cada resposta na sala, verifique 100% e encerre a Lab Machine.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.

[Voltar ao índice](README.md)
