# The Silverline Disclosure

Guia da sala [The Silverline Disclosure](https://tryhackme.com/room/thesilverlinedisclosure). O objetivo é reconstruir uma exfiltração a partir de um pacote KAPE, mesmo após o usuário apagar os itens recentes. Use a Lab Machine da sala e a Kali local conectada à VPN; a AttackBox não é necessária.

## 1. Coleta e triagem

Leia o caso no **TSS Operations Hub**. Anote o usuário investigado, a pasta fora de sua atribuição e o nome do pacote KAPE. Inicie apenas a Lab Machine. O pacote está na área de trabalho da estação forense e pode ser copiado pela conexão RDP indicada pela sala. Se o compartilhamento SMB estiver disponível, uma alternativa na Kali é:

```bash
smbclient //<IP>/C -U '<USUARIO>%<SENHA>' \
  -c 'get Users/<USUARIO>/Desktop/<PACOTE>.zip <PACOTE>.zip'
unzip <PACOTE>.zip -d evidence
```

Preserve a cópia original. O material inclui `$MFT`, `$Extend/$J`, as hives `NTUSER.DAT` e `UsrClass.dat`, listas de salto, histórico e cookies do Chrome e arquivos da Lixeira.

## 2. Pasta e arquivos acessados

No `UsrClass.dat` do usuário investigado, percorra `Local Settings\Software\Microsoft\Windows\Shell\BagMRU`. Localize o item que contém o nome da pasta restrita, decodificando valores binários em UTF-16LE, e use o *LastWrite* da chave para a hora de acesso. Os horários das hives e do diário USN devem ser tratados como UTC; confirme o fuso da ferramenta antes de responder.

Inspecione os arquivos `*.automaticDestinations-ms` e `*.customDestinations-ms` em `AppData/Roaming/Microsoft/Windows/Recent`. Procure os caminhos da pasta restrita e ordene os eventos. O primeiro documento aberto fora do escopo aparece antes dos demais arquivos que acabaram no pacote.

```bash
strings -el evidence/C/Users/<USUARIO>/AppData/Roaming/Microsoft/Windows/Recent/AutomaticDestinations/* \
  | grep -Ei 'Contracts|Talon|Proposal|Desktop'
```

## 3. Arquivo criado e transferência

Leia `$Extend/$J` para confirmar a criação e o nome do arquivo compactado. A lista de salto também registra seu caminho completo e revela o diretório usado para prepará-lo. O histórico do Chrome é um banco SQLite: junte `visits` e `urls`, filtre a data do incidente e encontre a última pesquisa do Google, seguida do acesso ao serviço de transferência.

```sql
SELECT datetime(v.visit_time/1000000-11644473600,'unixepoch') AS utc,
       u.url, u.title
FROM visits v JOIN urls u ON u.id=v.url
ORDER BY v.visit_time;
```

No banco `Network/Cookies`, filtre pelo domínio do serviço. O cookie que confirma o envio fornece `creation_utc`, em microssegundos desde 1601-01-01. Converta com a mesma expressão usada acima e arredonde ao segundo pedido pela sala. A criação do cookie é a evidência para a hora de envio; a primeira visita ao site não é.

## 4. Limpeza e recuperação

Na hive `NTUSER.DAT`, a chave `Explorer\WordWheelQuery` guarda os termos pesquisados no Explorer. Leia `MRUListEx` como uma sequência de inteiros de 32 bits: o primeiro índice aponta para a consulta mais recente. Os valores são UTF-16LE.

No diário USN, procure as exclusões de atalhos em `Recent` para identificar quando a lista foi limpa. Confira o mesmo período em `ComDlg32` na hive. Na Lixeira, o arquivo `$I` contém metadados de exclusão e o `$R` correspondente contém o arquivo real. Meça o tamanho em bytes do `$R`, depois extraia o `.7z` recuperado e leia os documentos para identificar o concorrente mencionado no programa.

```bash
find evidence/C -name '$R*.7z' -printf '%p %s bytes\n'
7z l '<CAMINHO_DO_ARQUIVO_RECUPERADO>'
7z x '<CAMINHO_DO_ARQUIVO_RECUPERADO>' -orecovered
```

Responda às perguntas na ordem e confirme que cada uma foi aceita. Ao chegar a 100%, encerre a Lab Machine.

[Voltar ao índice](README.md)

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | I have reviewed the case briefing and am ready to begin the investigation! | Pendente |
| 2 | 1 | When did j.mercer access the off-limits directory, in UTC? (Answer format: YYYY-MM-DD HH:MM:SS) | Pendente |
| 2 | 2 | What is the first file j.mercer accessed outside his job scope? | Pendente |
| 2 | 3 | What is the name of the archive that j.mercer created to store sensitive company data? | Pendente |
| 2 | 4 | In which directory did j.mercer stage the archive? (Answer format: C:\Path\To\Directory) | Pendente |
| 2 | 5 | What is the last Google search that j.mercer performed on the day of the incident? | Pendente |
| 2 | 6 | Locate the web-based file transfer service j.mercer used. When was the transfer sent, in UTC? (Answer format: YYYY-MM-DD HH:MM:SS) | Pendente |
| 2 | 7 | What was the last search term that j.mercer queried in File Explorer? | Pendente |
| 2 | 8 | At what time did j.mercer clear his Recent Items list, in UTC? (Answer format: YYYY-MM-DD HH:MM:SS) | Pendente |
| 2 | 9 | Recover the exfiltrated archive. What is its size in bytes? | Pendente |
| 2 | 10 | Recover the exfiltrated files. Who is identified as Silverline's primary competitor on the Talon program? | Pendente |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
