# Lunizz CTF

Sala: [Lunizz CTF](https://tryhackme.com/room/lunizzctfnd) · Categoria: Challenge

1. Inicie a Lab Machine e enumere portas e diretórios web. Encontre o executor de comandos na porta `5000` e o arquivo de texto esquecido que informa as credenciais do MySQL.
2. Entre no banco com o usuário indicado pelo arquivo. Examine os bancos e a tabela `runcheck` de `runornot`. Atualize a coluna que habilita a execução e volte ao executor web para obter um shell como `www-data`.
3. Enumere os diretórios na raiz do sistema, especialmente o diretório cujo nome se parece com `/proc`. Leia o script Python que mostra a transformação da senha por Base64 e bcrypt. Teste candidatos de uma lista local aplicando Base64 antes de `bcrypt.checkpw`; use a senha encontrada para acessar a conta de Adam.
4. Procure arquivos ocultos no Desktop de Adam. A nota destinada a Mason contém um link do Google Maps e uma pista sobre luzes. Identifique o fenômeno indicado e use a expressão correspondente como senha de Mason. Leia `user.txt` no diretório pessoal dele.
5. Inspecione serviços locais e processos privilegiados. O serviço PHP em `127.0.0.1:8080` aceita `password` e `cmdtype`. Use a senha descoberta na pista anterior e o comando `passwd` para definir uma senha conhecida para root. Entre com `su -` e leia `/root/r00t.txt`.
6. Encerre a Lab Machine.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Q1 | `CTF...` |
| - | 2 | Q2 | `r...` |
| - | 3 | Q3 | `pro...` |
| - | 4 | Q4 | `Nor...` |
| - | 5 | Q5 - flag do usuário | `thm...` |
| - | 6 | Q6 - flag de root | `thm...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
