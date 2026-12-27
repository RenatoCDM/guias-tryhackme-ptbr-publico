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

## Evidência por pergunta### Pergunta 1 - Chave do registro com payload codificado

No arquivo Autoruns, siga o comando PowerShell codificado até o local usado para **armazenar** o payload. Confirme no evento Sysmon de alteração de registro; envie a chave literal, não só a chave Run disparadora.

Resposta: `HKC...`

### Pergunta 2 - Nome da regra Sysmon

No evento Sysmon que escreveu o valor, leia `RuleName`. Essa propriedade traz o identificador da regra aplicada.

Resposta: `T15...`

### Pergunta 3 - Táticas MITRE

Use o ID da técnica no `RuleName` e abra a página correspondente no MITRE ATT&CK. Leia as táticas listadas e preserve a ordem pedida.

Resposta: `Per...`

### Pergunta 4 - Hora UTC do evento Sysmon

No mesmo registro Sysmon, leia `UtcTime` com milissegundos. Não converta para hora local.

Resposta: `202...`

### Pergunta 5 - ID e tipo do evento

Confira `EventID` e o tipo de alteração de registro na mensagem Sysmon. Envie ambos na ordem da pergunta.

Resposta: `13,...`

### Pergunta 6 - Serviço que o payload tenta iniciar

Decodifique o `-EncodedCommand` em UTF-16LE, repetindo uma segunda camada se houver. No script em texto claro, localize o serviço que ele tenta iniciar.

Resposta: `F...`

### Pergunta 7 - Porta local

No script decodificado, procure argumento de bind/listener ou URL local e leia a porta. Verifique que é porta local, não porta HTTP remota.

Resposta: `9...`

### Pergunta 8 - Processo a encerrar

Procure o comando que interrompe processo ou serviço no payload em texto claro. Copie o nome do processo alvo sem extensão se o enunciado assim pedir.

Resposta: `FXS...`

### Pergunta 9 - DLL a remover

No mesmo script, localize a operação de remoção da DLL e copie o caminho absoluto do arquivo.

Resposta: `C:\...`

### Pergunta 10 - ID de evento Windows do serviço

No Event Viewer, abra o log do serviço de impressão e filtre o evento de início/falha correspondente ao horário do payload. Leia o ID do evento nativo.

Resposta: `8...`

### Pergunta 11 - Nova impressora padrão

No log de impressão, encontre a alteração de impressora padrão no período investigado. Copie o nome exato da nova impressora.

Resposta: `Pri...`

### Pergunta 12 - Processo associado

No Procmon, filtre a alteração de impressora e leia o processo responsável em **Process Name**. Confirme pelo PID do mesmo evento.

Resposta: `spo...`

### Pergunta 13 - PID pai

Em **Tools → Process Tree** do Procmon, selecione o processo de impressão e abra suas propriedades. Leia **Parent PID**; não deduza pelo nome do serviço.

Resposta: `6...`

### Pergunta 14 - PID do processo com payload codificado

Na captura `Logfile.PML`, filtre PowerShell com `-EncodedCommand` e leia o PID do processo que carrega o payload.

Resposta: `3...`

### Pergunta 15 - Caminho parcial visível

No comando ou nos eventos de rede do PowerShell, extraia o caminho HTTP parcial enviado ao servidor. Preserve a barra inicial.

Resposta: `/ad...`

### Pergunta 16 - Framework e variável

Compare o caminho parcial do tráfego com perfis de C2 conhecidos. No script decodificado, leia o nome de variável que contém o perfil padrão e identifique o framework associado.

Resposta: `Emp...`

### Pergunta 17 - Outros caminhos esperados

Na página de perfil do framework, compare os demais caminhos esperados com o script. Transcreva os dois caminhos na ordem solicitada.

Resposta: `/ne...`

### Pergunta 18 - URI MITRE do framework

Abra a ficha do framework no MITRE ATT&CK e copie a URI da página do software, não a URL de busca.

Resposta: `htt...`

### Pergunta 19 - FQDN da máquina atacante

No Procmon, filtre `Operation is TCP Send` do processo com payload e leia o FQDN do destino remoto após a resolução DNS.

Resposta: `ec2...`

### Pergunta 20 - Outro processo conectado

Agrupe `TCP Send` por destino e encontre outro processo que se comunica com o mesmo FQDN. Copie seu nome.

Resposta: `exp...`

### Pergunta 21 - PID desse processo

Na linha desse segundo processo, leia `PID` e confirme com **Process Tree** para não misturar instâncias homônimas.

Resposta: `2...`

### Pergunta 22 - Primeira imagem carregada

Para o segundo processo, filtre `Operation is Load Image` e ordene por horário. Copie o caminho completo da primeira imagem carregada no intervalo.

Resposta: `C:\...`

### Pergunta 23 - Evento Sysmon entre os processos e ID

No Sysmon, correlacione os PIDs dos dois processos e filtre criação de thread remota. Leia o tipo do evento e seu ID juntos.

Resposta: `Cre...`

### Pergunta 24 - Hora UTC do primeiro evento

Entre os eventos Sysmon de thread remota com esse par de processos, ordene por `UtcTime` e copie o primeiro horário UTC com milissegundos.

Resposta: `202...`

### Pergunta 25 - Data e hora local

Volte ao mesmo evento no `Logfile.PML` do Procmon. Copie a data e hora **local** como a interface exibe, sem aplicar conversão manual adicional.

Resposta: `1/2...`

### Pergunta 26 - Primeira operação do segundo processo

Para o segundo processo e PID, ordene operações após a injeção. A primeira linha da sequência fornece o nome da operação solicitada.

Resposta: `Thr...`

### Pergunta 27 - Caminho de registro consultado

No mesmo intervalo, filtre `RegQueryValue` do segundo processo. Leia o caminho inteiro do valor de registro de versão do Windows.

Resposta: `HKL...`

### Pergunta 28 - Último módulo bem-sucedido na pilha

Abra a guia **Stack** do `RegQueryValue` bem-sucedido. Percorra até o último frame com resultado bem-sucedido e copie o nome do módulo, não o primeiro frame conhecido.

Resposta: `ntd...`

### Pergunta 29 - Módulo Empire provável

Associe a técnica observada de injeção à documentação do framework de C2 e identifique o módulo provável que executa injeção PowerShell entre processos.

Resposta: `Inv...`

### Pergunta 30 - ID MITRE da técnica

Na página MITRE ATT&CK da técnica de injeção de processo, leia o identificador no cabeçalho e confirme que corresponde à criação de thread remota.

Resposta: `T10...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.