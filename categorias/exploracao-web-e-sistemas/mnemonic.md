# Mnemonic

- Sala: [TryHackMe — Mnemonic](https://tryhackme.com/room/mnemonic)
- Categoria: exploração web e sistemas
- Técnicas: enumeração web, arquivos ZIP e chaves SSH, senha escondida em imagem e execução privilegiada de comandos.

## Reconhecimento e FTP

Varra todas as portas TCP com `nmap -p- -sV <IP>`. Os serviços incluem FTP, HTTP e SSH em uma porta alternativa. O `robots.txt` revela `/webmasters/`; enumere seus subdiretórios e extensões de arquivos até localizar o ZIP de backup. Use `zip2john <ARQUIVO>.zip > zip.hash` e `john --wordlist=<WORDLIST> zip.hash` para recuperar sua senha. A nota extraída indica o nome de uma conta FTP; teste a senha com Hydra, se necessário.

No FTP, procure as pastas `data-*`. A pasta com conteúdo guarda uma chave `id_rsa` e uma nota que identifica o usuário SSH. A chave tem frase secreta: converta-a com `ssh2john id_rsa > ssh.hash` e quebre-a com John. Conecte-se com `ssh -p <PORTA> -i id_rsa <USUARIO>@<IP>`.

## Pista da imagem

A sessão inicial é interrompida rapidamente. Inspecione os arquivos acessíveis no diretório pessoal e as pistas sobre a conta `condor`. Os nomes de duas pastas estão em Base64; decodifique-os com `printf '%s' '<NOME>' | base64 -d`. Um deles revela a flag de usuário; o outro aponta para uma imagem. Há também um arquivo de dados para o programa [Mnemonic](https://github.com/MustafaTanguner/Mnemonic). Use esse programa com a imagem e o arquivo de dados para revelar a senha da segunda conta. Não confunda a flag de usuário com a senha.

## Privilégios de root

Entre como `condor` e execute `sudo -l`. A permissão encontrada executa `/bin/examplecode.py` com Python como root. Leia o código: a opção de saída contém um ramo que chama `os.system(input(...))` quando a confirmação é um ponto (`.`). Execute `sudo /usr/bin/python3 /bin/examplecode.py`, selecione `0`, confirme com `.` e forneça `cat /root/root.txt` no prompt de comando. A pergunta da sala pede o MD5 do texto interno da flag, preservando `THM{...}` no formato da resposta. Calcule com `printf '%s' '<TEXTO_INTERNO>' | md5sum`; não inclua as chaves no texto submetido ao MD5.

## Referência

- [Análise técnica de Mnemonic](https://www.aldeid.com/wiki/TryHackMe-Mnemonic)

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Iniciar a sala | Sem resposta (Check) |
| 2 | 1 | How many open ports? | `3...` |
| 2 | 2 | what is the ssh port number? | `13...` |
| 2 | 3 | what is the name of the secret file? | `bac...` |
| 3 | 1 | ftp user name? | `ftp...` |
| 3 | 2 | ftp password? | `lov...` |
| 3 | 3 | What is the ssh username? | `jam...` |
| 3 | 4 | What is the ssh password? | `blu...` |
| 3 | 5 | What is the condor password? | `pas...` |
| 4 | 1 | user.txt | `THM{a5f...}` |
| 4 | 2 | root.txt | `THM{2a4...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
