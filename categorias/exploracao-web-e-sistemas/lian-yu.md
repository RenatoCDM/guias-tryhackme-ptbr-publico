# Lian_Yu

Sala: [Lian_Yu](https://tryhackme.com/room/lianyu) · Categoria: Challenge

## Enumeração web

### Pergunta 1 - iniciar sala

Inicie a Lab Machine, conecte a Kali à VPN e confirme que o IP da instância aparece no painel. Esta pergunta só pede marcar a etapa.

Resposta: Sem resposta; clique em **Check**.

### Pergunta 2 - porta

Enumere os serviços com `nmap -Pn -sC -sV -p- <IP>` e inspecione o código-fonte do site. Execute `gobuster dir -u http://<IP>/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt`; a rota encontrada leva a outra página cujo HTML indica uma porta ou número de diretório. Copie esse número.

Resposta: `2...`

### Pergunta 3 - arquivo

No diretório indicado, enumere arquivos com extensão `.ticket`, por exemplo `gobuster dir -u http://<IP>/island/<NUMERO>/ -w <LISTA> -x ticket`. Copie o nome do arquivo descoberto, com extensão, e abra-o para a próxima pergunta.

Resposta: `gre...`

### Pergunta 4 - senha

Leia o conteúdo do arquivo `.ticket` e decodifique a cadeia Base58. Teste o resultado no FTP com o usuário revelado pela página web.

Resposta: `!#t...`

## FTP, imagens e SSH

Entre no FTP com o usuário revelado pela página. Baixe os arquivos e examine também entradas ocultas com `ls -la`; um arquivo oculto indica o usuário SSH. Confira as assinaturas dos arquivos de imagem com `file` e `xxd`.

### Pergunta 5 - senha

Corrija o cabeçalho PNG danificado de `Leave_me_alone.png` para abrir a imagem. Ela mostra a pista da senha de esteganografia. Use a frase em `steghide extract -sf aa.jpg` e confirme que o ZIP foi extraído.

Resposta: `sha...`

### Pergunta 6 - flag do usuário

Abra o ZIP extraído e leia o arquivo com a senha SSH. Entre com o usuário indicado pelo FTP, confirme `whoami` e leia `cat ~/user.txt`.

Resposta: `THM{P30...}`

## Root

### Pergunta 7 - flag de root

Rode `sudo -l`. A permissão para executar `pkexec` como root permite `sudo pkexec /bin/bash`. Confirme `id`, leia `/root/root.txt` e encerre a Lab Machine.

Resposta: `THM{MY_...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
