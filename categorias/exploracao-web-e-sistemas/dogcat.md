# dogcat

Sala: [dogcat](https://tryhackme.com/room/dogcat) · Categoria: Challenge

## Leitura de arquivos e execução de código

1. Inicie a Lab Machine e conecte a Kali local à VPN. O site em HTTP oferece `?view=dog` e `?view=cat`. Teste o parâmetro `view`: a validação procura essas palavras no texto, mas o valor entra em uma inclusão de arquivo PHP.
2. Use `php://filter/convert.base64-encode/resource=cats/../flag` para ler o código de `flag.php`, decodificando a saída com Base64. Repita com `cats/../index` para entender a inclusão e o parâmetro `ext`, que permite evitar a extensão `.php` adicionada por padrão.
3. Leia `/var/log/apache2/access.log` por LFI com um caminho que contenha `dog` e use `ext=` vazio. Injete uma rotina PHP curta no cabeçalho `User-Agent` de uma requisição, depois inclua o log com a LFI e forneça um comando simples por query string. Se o log apresentar erro de parsing, inspecione seu conteúdo codificado por `php://filter`: uma entrada PHP inválida anterior interrompe a execução do arquivo inteiro. Reiniciar a VM pode fornecer um log limpo.
4. Com execução como `www-data`, leia o arquivo da primeira flag na árvore web e procure o arquivo da segunda em `/var/www`.

## Contêiner e host

5. Execute `sudo -l` e observe a permissão de `/usr/bin/env`. Use `sudo env /bin/sh` para virar root **dentro do contêiner** e leia a terceira flag em `/root`.
6. Confirme o ambiente com `/.dockerenv` ou `/proc/1/cgroup`. Examine `/opt/backups/backup.sh`: o arquivo é gravável a partir do contêiner e executado periodicamente pelo host. Substitua temporariamente seu conteúdo por um callback para a Kali, inicie um listener e espere a execução agendada. O shell recebido pertence ao host, onde está a quarta flag em `/root/flag4.txt`.
7. Encerre a máquina e elimine artefatos locais depois da coleta.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | What is flag 1? | `THM{Th1...}` |
| - | 2 | What is flag 2? | `THM{LF1...}` |
| - | 3 | What is flag 3? | `THM{D1f...}` |
| - | 4 | What is flag 4? | `THM{esc...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
