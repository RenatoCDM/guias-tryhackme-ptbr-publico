# Investigating Windows 3.x

Guia da sala [Investigating Windows 3.x](https://tryhackme.com/room/investigatingwindows3). Inicie somente a Lab Machine e use a Kali local com VPN ou a área de trabalho remota embutida na página. A VM traz uma captura `Logfile.PML` e um arquivo do Autoruns na área de trabalho. A investigação tem duas cadeias: persistência e abuso dos serviços de impressão, seguidos por um stager e injeção entre processos. O guia mostra como obter as evidências, sem entregar as respostas completas.

## 1. Persistência e evento Sysmon

Abra o arquivo do Autoruns e examine entradas de inicialização cujo destino está ausente ou cuja linha de comando contém PowerShell codificado. Siga o caminho usado como **armazenamento do payload**, que pode ser diferente da chave `Run` que o inicia. No Event Viewer, acesse `Applications and Services Logs → Microsoft → Windows → Sysmon → Operational` e procure a escrita desse valor. Anote `RuleName`, `UtcTime`, ID e tipo do evento. Consulte o ID de técnica no [MITRE ATT&CK](https://attack.mitre.org/) para obter as táticas.

Uma busca por eventos de alteração de registro pode ser feita dentro da VM:

```powershell
Get-WinEvent -FilterHashtable @{
  LogName='Microsoft-Windows-Sysmon/Operational'; Id=13
} | Where-Object { $_.Message -match 'CurrentVersion|Debug' } |
  Select-Object -First 15 TimeCreated,Message
```

Use o caminho literal mostrado no evento; nos formulários da sala, preserve as barras invertidas.

## 2. Decodificar o payload sem executá-lo

Extraia a string Base64 do valor de registro e decodifique como UTF-16LE, formato usado pelo `powershell -EncodedCommand`. Se o script contiver uma segunda camada codificada, repita a decodificação até obter o texto claro. Analise os comandos, sem rodá-los:

```powershell
$script = [Text.Encoding]::Unicode.GetString([Convert]::FromBase64String($valor))
$script | Out-File C:\payload-decodificado.txt
```

Identifique o serviço iniciado, porta local, processo encerrado, DLL removida e caminhos HTTP. Correlacione o serviço com o log nativo correspondente no Event Viewer. Procure a alteração de impressora padrão e o processo responsável. No Process Monitor, abra `Logfile.PML`, use **Tools → Process Tree** e inspecione **Parent PID** nas propriedades do processo; evite inferir o PID pelo nome do serviço.

## 3. Perfil de comunicação e domínio remoto

Filtre a captura por eventos de rede do processo PowerShell com comando codificado. Um caminho HTTP parcial e nomes de variáveis do script apontam para o framework de comando e controle. Compare os demais caminhos de seu perfil com o que aparece nos logs. Use a página do software no ATT&CK para registrar a URI solicitada.

No Procmon, filtre `Operation is TCP Send` e agrupe por destino. O mesmo domínio remoto aparece em outro processo. Anote o nome, PID e o primeiro `Load Image` associado a ele. A correlação entre o processo de origem e o de destino é confirmada no Sysmon pelo evento de criação de thread remota; registre a hora UTC do primeiro evento.

## 4. Procmon, injeção e reconhecimento

Volte ao `Logfile.PML` no horário local correspondente ao evento Sysmon. A diferença entre hora local e UTC importa: copie os valores de cada ferramenta como ela os exibe. Filtre por PID e pelas operações posteriores para identificar a primeira ação do segundo processo. Em seguida, procure `RegQueryValue` nesse intervalo; uma consulta a dados de versão do Windows revela reconhecimento da vítima. A pergunta sobre o módulo da pilha pede **o último frame da aba Stack que teve resultado bem-sucedido**, e não o primeiro módulo conhecido da lista.

Por fim, associe a técnica de injeção ao módulo do framework e ao ID ATT&CK. Antes de enviar cada resposta, confira formato, pontuação e caminhos literais; a sala aceita uma grafia específica em alguns campos. Confirme 100%, encerre a Lab Machine e remova arquivos temporários criados na VM.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Chave do registro com payload codificado | `HKC...` |
| - | 2 | Nome da regra Sysmon | `T15...` |
| - | 3 | Táticas MITRE | `Per...` |
| - | 4 | Hora UTC do evento Sysmon | `202...` |
| - | 5 | ID e tipo do evento | `13,...` |
| - | 6 | Serviço que o payload tenta iniciar | `F...` |
| - | 7 | Porta local | `92...` |
| - | 8 | Processo a encerrar | `FXS...` |
| - | 9 | DLL a remover | `C:\...` |
| - | 10 | ID de evento Windows do serviço | `8...` |
| - | 11 | Nova impressora padrão | `Pri...` |
| - | 12 | Processo associado | `spo...` |
| - | 13 | PID pai | `6...` |
| - | 14 | PID do processo com payload codificado | `30...` |
| - | 15 | Caminho parcial visível | `/ad...` |
| - | 16 | Framework e variável | `Emp...` |
| - | 17 | Outros caminhos esperados | `/ne...` |
| - | 18 | URI MITRE do framework | `htt...` |
| - | 19 | FQDN da máquina atacante | `ec2...` |
| - | 20 | Outro processo conectado | `exp...` |
| - | 21 | PID desse processo | `26...` |
| - | 22 | Primeira imagem carregada | `C:\...` |
| - | 23 | Evento Sysmon entre os processos e ID | `Cre...` |
| - | 24 | Hora UTC do primeiro evento | `202...` |
| - | 25 | Data e hora local | `1/2...` |
| - | 26 | Primeira operação do segundo processo | `Thr...` |
| - | 27 | Caminho de registro consultado | `HKL...` |
| - | 28 | Último módulo bem-sucedido na pilha | `ntd...` |
| - | 29 | Módulo Empire provável | `Inv...` |
| - | 30 | ID MITRE da técnica | `T10...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
