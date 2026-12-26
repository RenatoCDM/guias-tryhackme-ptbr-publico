# Watcher

Sala: [Watcher](https://tryhackme.com/room/watcher) · Categoria: Challenge

## Web, LFI e FTP

1. Inicie a Lab Machine, conecte a Kali à VPN e enumere FTP, SSH e HTTP. No site, consulte `robots.txt` para descobrir a primeira flag e um arquivo protegido.
2. Observe os links dos artigos: o parâmetro que seleciona o artigo é vulnerável a inclusão local. Use-o para ler o arquivo protegido e recuperar credenciais de FTP.
3. Entre no FTP, leia a segunda flag e verifique a pasta `files`, que aceita upload. Envie um arquivo PHP de teste para essa pasta e chame-o por meio da LFI para obter execução como `www-data`. Procure a terceira flag em diretórios web não listados na página inicial.

## Escalada entre usuários

4. Execute `sudo -l`: `www-data` pode executar comandos como `toby`. Leia a quarta flag no diretório desse usuário.
5. Examine a pasta `jobs` de Toby e as tarefas cron. Um script executado como `mat` pode ser alterado por Toby. Use-o para obter acesso a Mat e ler a quinta flag.
6. Como Mat, confira `sudo -l` e a aplicação Python que pode rodar como `will`. O script importa um módulo de um diretório gravável por Mat. Altere temporariamente o módulo para executar um comando sob Will e leia a sexta flag.
7. Busque arquivos de backup acessíveis a Will. Um arquivo codificado em Base64 contém uma chave SSH privada; decodifique-a, ajuste as permissões e use-a para autenticar como root. Leia a sétima flag e encerre a VM.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Flag 1 | `FLA...` |
| - | 2 | Flag 2 | `FLA...` |
| - | 3 | Flag 3 | `FLA...` |
| - | 4 | Flag 4 | `FLA...` |
| - | 5 | Flag 5 | `FLA...` |
| - | 6 | Flag 6 | `FLA...` |
| - | 7 | Flag 7 | `FLA...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
