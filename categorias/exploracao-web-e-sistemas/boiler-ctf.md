# Boiler CTF

[Sala na TryHackMe](https://tryhackme.com/room/boilerctf2) · Challenge · FTP anônimo, CMS, SSH e SUID

Inicie somente a Lab Machine e conecte a Kali local pela VPN. Varra todas as portas com `nmap -sC -sV -p- <IP>`, pois o SSH usa uma porta alta. No FTP, entre como `anonymous` e use `ls -la` para localizar um arquivo oculto; registre a extensão pedida e leia seu conteúdo com atenção aos despistes. Examine também o serviço HTTP na porta 10000, mas valide versão e requisitos antes de tentar uma exploração.

## CMS e shell inicial

Enumere diretórios no HTTP da porta 80 até identificar o CMS e seu nome para a pergunta. Aprofunde a busca em componentes e diretórios de teste: o alvo útil não fica na página inicial. O componente vulnerável permite execução de comandos; confirme o comportamento com um comando simples e localize o arquivo de log com credenciais. Anote o nome desse arquivo para a pergunta e use o usuário encontrado para entrar por SSH na porta identificada durante o scan.

No shell, leia scripts e arquivos no diretório pessoal. Um script periódico contém a senha de outra conta; seu nome base responde a uma pergunta da sala. Troque para essa conta e leia `user.txt`, incluindo a pontuação final do texto.

## Elevação de privilégios

Execute `sudo -l`, mas continue a enumeração se a regra não for útil. Liste binários SUID com `find / -perm -4000 -type f 2>/dev/null`. Uma cópia de `find` com SUID permite executar um shell preservando o UID efetivo por `-exec /bin/sh -p`. Confirme com `id` e leia `root.txt`. A resposta final da sala é uma frase, não uma flag no formato `THM{...}`.

Envie somente os valores encontrados no laboratório e encerre a Lab Machine. O guia não inclui respostas prontas.

## Referência complementar

- [Análise de Boiler CTF](https://medium.com/@rayenhafsawy/boiler-ctf-tryhackme-walkthrough-1b00d72a6ff2) — cadeia FTP, CMS, credenciais e SUID.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Extensão após login anônimo | `t...` |
| 1 | 2 | Serviço na porta mais alta | `s...` |
| 1 | 3 | Serviço na porta 10000 | `Web...` |
| 1 | 4 | Serviço explorável? | `n...` |
| 1 | 5 | CMS acessível | `Joo...` |
| 1 | 6 | Continuar enumeração | Sem resposta; clique em **Check** |
| 1 | 7 | Arquivo interessante | `log...` |
| 2 | 1 | Arquivo com senha do outro usuário | `bac...` |
| 2 | 2 | user.txt | `You...` |
| 2 | 3 | Recurso explorado para obter root | `fi...` |
| 2 | 4 | root.txt | `It ...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
