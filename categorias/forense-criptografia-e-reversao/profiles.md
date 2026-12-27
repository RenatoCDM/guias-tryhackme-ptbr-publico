# Profiles

Sala: [Profiles](https://tryhackme.com/room/profilesroom) · Categoria: Challenge

## Preparação

Baixe o ZIP e extraia `linux.mem` em um volume com pelo menos 5 GB livres. A captura tem cerca de 4 GB; analise-a somente em modo leitura. Use Volatility 3 com símbolos Linux correspondentes ao kernel mostrado por `vol -f linux.mem banners`. Depois de colocar os símbolos em `symbols`, defina `VOL='vol -q -s symbols -f linux.mem'`; nos exemplos abaixo, `$VOL` executa esse comando com o plugin indicado.

## Resolução

### Pergunta 1 - Exposed root password

Execute `$VOL linux.bash.Bash` e examine as tentativas de `su` em ordem cronológica. Em uma delas, a senha de root foi anexada por engano ao nome da conta na própria linha de comando. Separe o prefixo do nome de usuário do trecho restante e use apenas a senha exposta.

Resposta: `Ftr...`

### Pergunta 2 - Approximate access time of `users.db`

Na mesma saída de `linux.bash.Bash`, encontre a execução de `sqlite3 users.db`. Converta o timestamp da linha para o formato pedido pela sala; a pergunta pede o horário aproximado de acesso ao banco, não a hora de criação do arquivo.

Resposta: `202...`

### Pergunta 3 - MD5 of malicious file

No histórico Bash, acompanhe a sequência de `wget`, compilação e execução para identificar o caminho do binário suspeito. Localize-o em `$VOL linux.pagecache.Files` e recupere seus bytes com `$VOL linux.pagecache.InodePages --find CAMINHO --dump`. Compare o tamanho do dump ao tamanho indicado pelo inode e calcule `md5sum` sobre o arquivo recuperado completo.

Resposta: `051...`

### Pergunta 4 - Malicious actor IP:port

Execute `$VOL linux.sockstat.Sockstat` e filtre conexões `ESTABLISHED` associadas aos processos de shell da sequência anterior. Compare o IP remoto com o host de download visto no histórico Bash. Envie o par remoto `IP:porta`, sem a porta local efêmera.

Resposta: `10....`

### Pergunta 5 - Cronjob path and inode

Em `$VOL linux.pagecache.Files`, filtre caminhos sob `/var/spool/cron/crontabs/`. Leia a coluna de inode decimal da entrada relacionada à persistência e combine-a com o caminho completo, separados por dois-pontos. Não use o inode hexadecimal ou o número de PID.

Resposta: `/va...`

### Pergunta 6 - Cronjob command

Use o caminho da pergunta anterior em `$VOL linux.pagecache.InodePages --find CAMINHO --dump`. Abra os bytes recuperados e copie a linha inteira da tarefa agendada, incluindo cinco campos de tempo, nome do comando e argumentos. Confira a referência ao artefato malicioso identificado no histórico.

Resposta: `* *...`

Apague a cópia extraída da memória e o ZIP após a análise.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
