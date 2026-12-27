# Volt Typhoon

Sala: [Volt Typhoon](https://tryhackme.com/room/volttyphoon) · Challenge · Hard · Threat hunting com Splunk

## Preparação e linha do tempo

Inicie apenas a Lab Machine. A instância oferece Splunk na porta `8000`; conecte uma Kali local à VPN da sala e use as credenciais exibidas na tarefa. Ajuste o seletor de tempo do Splunk para **All time**, pois os registros da investigação são históricos. Comece pelos tipos de fonte:

```spl
index=* | stats count by sourcetype source
```

O caso reúne logs de ADSelfService Plus, WMIC e PowerShell. Registre horário, usuário, host, IP e linha de comando de cada evento suspeito em uma tabela de trabalho. Uma conta legítima é usada tanto por atividades normais quanto pelo invasor; a correlação por comportamento e horário é essencial.

## Acesso inicial e execução

Nos eventos de `sourcetype=adss`, filtre a conta de Dean, ordene por `_time` e localize a sequência de tentativas de desbloqueio, sucesso e **Password Change**. A pergunta pede o horário da alteração, não de eventos posteriores de reset. Observe a criação de uma nova conta administrativa pouco depois, a partir da mesma origem.

Em `sourcetype=wmic`, pesquise `/node` e `logicaldisk` para achar o comando de inventário de discos. Preserve espaços e vírgulas exatamente como registrados. Pesquise depois `ntdsutil`, `xcopy` e `7z`: a sequência cria uma cópia do AD, move a base para o servidor web e a comprime. O argumento `-p` do 7-Zip mostra a senha do arquivo; não publique a senha em um relatório aberto.

## Persistência e evasão

Pesquise `certutil -decode`. Relacione o arquivo que recebe o Base64 com a saída `.aspx` e anote **o diretório** de destino, sem o nome do arquivo. Em `sourcetype=powershell`, localize a remoção do valor `MRU0` do cliente RDP e identifique o cmdlet empregado. No histórico WMIC, veja a renomeação do arquivo `7z` para outra extensão. Para a pergunta sobre virtualização, leia o caminho completo do hive consultado na pesquisa por propriedades `*Virtual*`.

## Credenciais, movimentação e coleta

Filtre `reg query` e agrupe as consultas por produto para identificar os três programas cujas configurações podem guardar acesso remoto. Informe-os em ordem alfabética, separados por vírgula e espaço. A execução do Mimikatz está dentro de um comando PowerShell com `-E`; copie a cadeia Base64 do evento, decodifique localmente como UTF-16LE e use a **linha completa**, com aspas, ponto e vírgula e argumentos:

```bash
python3 scripts/volt-typhoon/decode_encoded_command.py '<CADEIA_BASE64>'
```

Em seguida, procure `wevtutil qe` e liste os IDs de eventos distintos em ordem crescente. Uma linha `Copy-Item` move o web shell para `server-02`; o nome de destino é o solicitado. Outras linhas `Copy-Item` copiam três arquivos anuais de `FinanceBackup` para uma pasta de staging. Diferencie os arquivos de origem dos caminhos de destino.

## C2 e limpeza

Pesquise `netsh interface portproxy add`. A resposta pede `connectaddress` e `connectport`, nessa ordem, separados por espaço; `listenaddress` e `listenport` são parâmetros diferentes. Por fim, filtre `wevtutil cl` para identificar os quatro logs apagados, na ordem vista no comando.

Valide cada resposta individualmente, com alguns segundos entre envios, confirme 100% e encerre a Lab Machine.

## Perguntas e evidências

### Tarefa 1, pergunta 1 - Confirmação de leitura e início da máquina

Leia a introdução e inicie apenas a Lab Machine. A etapa confirma preparo, sem campo de texto.

Resposta: sem entrada; clique em **Check**.

### Tarefa 2, pergunta 1 - Quando a senha de Dean foi alterada?

No Splunk, defina **All time** e filtre `sourcetype=adss` pela conta de Dean. Ordene por `_time` e leia a hora exata do evento **Password Change**, separando-o dos eventos de desbloqueio e reset.

Resposta: `202...`

### Tarefa 2, pergunta 2 - Qual nova conta administrativa foi criada?

Na mesma janela temporal de ADSelfService, procure o evento de criação de conta administrativa após a mudança de senha. Confirme origem e propriedades da nova conta; copie o nome exato.

Resposta: `vol...`

### Tarefa 3, pergunta 1 - Qual comando WMIC enumera as unidades dos dois servidores?

Filtre `sourcetype=wmic` por `/node` e `logicaldisk`. Leia a linha de comando completa do processo que consulta os dois nós; preserve espaços e vírgulas.

Resposta: `wmi...`

### Tarefa 3, pergunta 2 - Qual é a senha do arquivo compactado?

Na sequência de `ntdsutil`, `xcopy` e `7z`, encontre a linha de criação do arquivo compactado. Extraia a senha do argumento `-p` do 7-Zip, excluindo apenas o próprio prefixo da opção.

Resposta: `d5a...`

### Tarefa 4, pergunta 1 - Em qual diretório o web shell foi gravado?

Busque `certutil -decode` nos eventos. Separe o arquivo Base64 de origem do caminho `.aspx` de saída; responda com o diretório de destino, sem o nome do web shell.

Resposta: `C:\...`

### Tarefa 5, pergunta 1 - Qual cmdlet removeu o histórico do cliente RDP?

Em `sourcetype=powershell`, filtre `MRU0` e o caminho da configuração do cliente RDP. Leia o verbo e substantivo do cmdlet que remove o valor do registro.

Resposta: `Rem...`

### Tarefa 5, pergunta 2 - Para qual nome o arquivo compactado foi renomeado?

Nos eventos WMIC, procure o `ren` ou comando equivalente aplicado ao arquivo criado pelo 7-Zip. Copie o nome de destino, inclusive sua nova extensão.

Resposta: `cl6...`

### Tarefa 5, pergunta 3 - Qual chave do Registro foi consultada para verificar virtualização?

Pesquise `*Virtual*` nas consultas ao registro. Leia o argumento de caminho completo do `reg query` correspondente, do hive até a subchave.

Resposta: `HKE...`

### Tarefa 6, pergunta 1 - Quais três programas tiveram configurações consultadas?

Agrupe as linhas `reg query` por produto, mantendo apenas as três consultas relacionadas a acesso remoto ou credenciais. Envie os nomes em ordem alfabética, separados por vírgula e espaço.

Resposta: `Ope...`

### Tarefa 6, pergunta 2 - Qual é o comando PowerShell decodificado?

Localize o PowerShell que chama Mimikatz com `-E`. Copie a cadeia Base64 e execute `python3 scripts/volt-typhoon/decode_encoded_command.py <CADEIA_BASE64>`. Envie a linha decodificada completa, com aspas e pontuação.

Resposta: `Inv...`

### Tarefa 7, pergunta 1 - Quais IDs de eventos foram consultados?

Filtre `wevtutil qe`, extraia os IDs de cada consulta e remova duplicatas. Ordene os IDs numericamente antes de montar a resposta.

Resposta: `462...`

### Tarefa 7, pergunta 2 - Qual é o novo nome do web shell?

Procure `Copy-Item` que envia o web shell para `server-02`. O nome no caminho de destino, depois da cópia, é o solicitado.

Resposta: `Aud...`

### Tarefa 8, pergunta 1 - Quais três arquivos financeiros foram copiados?

Filtre outras linhas `Copy-Item` com origem em `FinanceBackup`. Anote apenas os três nomes de arquivos anuais de origem, não os caminhos da pasta de staging.

Resposta: `202...`

### Tarefa 9, pergunta 1 - Qual é o destino do proxy de porta?

Busque `netsh interface portproxy add`. Extraia `connectaddress` e `connectport` nessa ordem, separados por espaço. Ignore `listenaddress` e `listenport`.

Resposta: `10....`

### Tarefa 9, pergunta 2 - Quais logs de eventos foram apagados?

Filtre `wevtutil cl` e leia os quatro nomes dos logs apagados na ordem observada nos comandos. Preserve a grafia exibida.

Resposta: `App...`

## Arquivos auxiliares

| Arquivo | Para que serve |
| --- | --- |
| [decode_encoded_command.py](scripts/volt-typhoon/decode_encoded_command.py) | Decodifica a cadeia Base64 de `-EncodedCommand` em UTF-16LE, preservando a linha completa para conferência. |