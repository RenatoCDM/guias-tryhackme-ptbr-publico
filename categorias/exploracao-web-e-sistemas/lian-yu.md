# Lian_Yu

Sala: [Lian_Yu](https://tryhackme.com/room/lianyu) · Categoria: Challenge

## Enumeração web

1. Inicie a Lab Machine e use a Kali na VPN. Enumere os serviços com `nmap -sC -sV -p- IP`. Examine o código fonte da página web.
2. Faça enumeração de diretórios com `gobuster dir -u http://IP/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt`. O caminho encontrado leva a uma segunda página, cujo código fonte contém outra pista.
3. No diretório indicado, enumere arquivos com a extensão `.ticket`, por exemplo com `gobuster dir -u http://IP/island/2100/ -w LISTA -x ticket`. Decodifique o conteúdo do ticket em Base58 para obter a senha do FTP.

## FTP, imagens e SSH

4. Entre no FTP com o usuário revelado pela página. Baixe os arquivos e examine também entradas ocultas com `ls -la`. Um arquivo oculto indica o usuário SSH.
5. Confira as assinaturas dos arquivos de imagem com `file` e `xxd`. Corrija o cabeçalho PNG danificado de `Leave_me_alone.png` para exibir a pista da senha de esteganografia.
6. Extraia o conteúdo de `aa.jpg` com `steghide extract -sf aa.jpg`. Abra o ZIP extraído e leia o arquivo que contém a senha SSH.
7. Acesse o SSH com o usuário indicado pelo FTP e a senha obtida na imagem. Leia `user.txt`.

## Root

8. Rode `sudo -l`. A permissão para executar `pkexec` como root permite `sudo pkexec /bin/bash`. Leia `/root/root.txt` e encerre a Lab Machine.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Q1 - iniciar sala | Sem resposta; clique em **Check** |
| - | 2 | Q2 - porta | `21...` |
| - | 3 | Q3 - arquivo | `gre...` |
| - | 4 | Q4 - senha | `!#t...` |
| - | 5 | Q5 - senha | `sha...` |
| - | 6 | Q6 - flag do usuário | `THM{P30...}` |
| - | 7 | Q7 - flag de root | `THM{MY_...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
