# Mnemonic

- Sala: [TryHackMe — Mnemonic](https://tryhackme.com/room/mnemonic)
- Categoria: exploração web e sistemas
- Técnicas: enumeração web, arquivos ZIP e chaves SSH, senha escondida em imagem e execução privilegiada de comandos.

## Reconhecimento e FTP

Varra todas as portas TCP com `nmap -p-`. Os serviços incluem FTP, HTTP e SSH em uma porta alternativa. O `robots.txt` revela `/webmasters/`; enumere seus subdiretórios e extensões de arquivos até localizar `backups.zip`. Use `zip2john` e John com uma lista de palavras para recuperar a senha do arquivo. A nota extraída indica o nome de uma conta FTP; teste a senha com Hydra, se necessário.

No FTP, procure as pastas `data-*`. A pasta com conteúdo guarda uma chave `id_rsa` e uma nota que identifica o usuário SSH. A chave tem frase secreta: converta-a com `ssh2john` e quebre-a com John. Conecte-se ao SSH usando a porta encontrada no primeiro passo.

## Pista da imagem

A sessão inicial é interrompida rapidamente. Inspecione os arquivos acessíveis no diretório pessoal e as pistas sobre a conta `condor`. Os nomes de duas pastas estão em Base64: um decodifica para uma flag de usuário; o outro aponta para uma imagem. Há também um arquivo de dados para o programa [Mnemonic](https://github.com/MustafaTanguner/Mnemonic). Use esse programa com a imagem e o arquivo de dados para revelar a senha da segunda conta. Não confunda a flag de usuário com a senha.

## Privilégios de root

Entre como `condor` e execute `sudo -l`. A permissão encontrada executa `/bin/examplecode.py` com Python como root. Leia o código: a opção de saída contém um ramo que chama `os.system(input(...))` quando a confirmação é um ponto (`.`). Nesse prompt, forneça `/bin/bash`; confira com `id` e leia o arquivo de root. A pergunta da sala pede o MD5 do texto interno da flag, preservando `THM{...}`.

## Referência

- [Análise técnica de Mnemonic](https://www.aldeid.com/wiki/TryHackMe-Mnemonic)

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Pergunta não registrada na ficha | Pendente |
| 2 | 1 | How many open ports? | Pendente |
| 2 | 2 | what is the ssh port number? | Pendente |
| 2 | 3 | what is the name of the secret file? | Pendente |
| 3 | 1 | ftp user name? | Pendente |
| 3 | 2 | ftp password? | Pendente |
| 3 | 3 | What is the ssh username? | Pendente |
| 3 | 4 | What is the ssh password? | Pendente |
| 3 | 5 | What is the condor password? | Pendente |
| 4 | 1 | user.txt | Pendente |
| 4 | 2 | root.txt | Pendente |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
