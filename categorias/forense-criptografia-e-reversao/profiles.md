# Profiles

Sala: [Profiles](https://tryhackme.com/room/profilesroom) · Categoria: Challenge

## Preparar a imagem de memória

1. Baixe o ZIP da tarefa e extraia `linux.mem` em um volume com pelo menos 5 GB livres. A captura tem cerca de 4 GB e deve ser tratada como evidência somente leitura.
2. Use Volatility 3 com símbolos Linux correspondentes à versão do kernel. Primeiro execute `vol -f linux.mem banners` e compare a versão completa ao pacote de símbolos. Defina uma função para repetir `vol -q -s symbols -f linux.mem` nos plugins seguintes.

## Reconstruir atividade e artefatos

3. Rode `linux.bash.Bash` e procure `sqlite3 users.db`, comandos `su` e downloads `wget`. O histórico revela uma tentativa de login em que a senha de root foi acidentalmente anexada ao nome da conta. O timestamp da linha com SQLite fornece o acesso aproximado ao banco.
4. A sequência de download, compilação e execução no histórico aponta para o binário malicioso. Use `linux.pagecache.Files` para localizar seu inode e `linux.pagecache.InodePages --find CAMINHO --dump` para recuperar os bytes. Compare o tamanho recuperado ao tamanho do inode antes de calcular `md5sum`.
5. Execute `linux.sockstat.Sockstat`. Identifique a conexão `ESTABLISHED` herdada por processos de shell e compare o IP remoto ao host de download visto no histórico. Use o par remoto `IP:porta`, não a porta local efêmera.
6. Filtre `linux.pagecache.Files` por `/var/spool/cron/crontabs/`. A pergunta pede caminho completo e número decimal do inode separados por dois pontos. Recupere o conteúdo da entrada com `linux.pagecache.InodePages` e informe a linha inteira da tarefa agendada, incluindo os cinco campos de tempo.
7. Elimine a cópia extraída e o ZIP após concluir a análise.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Exposed root password | `Ftr...` |
| - | 2 | Approximate access time of `users.db` | `202...` |
| - | 3 | MD5 of malicious file | `051...` |
| - | 4 | Malicious actor IP:port | `10....` |
| - | 5 | Cronjob path and inode | `/va...` |
| - | 6 | Cronjob command | `* *...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
