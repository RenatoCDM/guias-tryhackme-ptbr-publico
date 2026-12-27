# Retro

Sala: [Retro](https://tryhackme.com/room/retro) · Categoria: Challenge

## Pergunta 1 - Diretório oculto do site

Inicie somente a Lab Machine e use a Kali local pela VPN. O alvo não responde a ICMP; varra com `nmap -Pn -sC -sV -p- IP`. Enumere diretórios do IIS com `gobuster` ou `ffuf` e abra o caminho que contém o blog WordPress. O nome desse diretório é a primeira resposta.

Resposta: `/re...`

## Pergunta 2 - user.txt

Examine posts, comentários e autores do blog. Um comentário em *Ready Player One* revela uma senha ligada ao autor. Teste-a no painel WordPress e no RDP exposto. No desktop do usuário, procure o arquivo da primeira flag com `dir /a` e confira extensões duplicadas antes de lê-lo.

Resposta: `3b9...`

## Pergunta 3 - root.txt

Para elevar privilégios, o arquivo `hhupd.exe` indica CVE-2019-1388 e o fluxo de certificado/UAC. Uma alternativa é editar um arquivo de tema PHP com acesso de administrador ao WordPress, obter execução como identidade do IIS e avaliar `whoami /priv` para uma técnica de impersonação apropriada à versão do Windows. Confirme a versão antes de usar CVE-2017-0213 por outra rota.

Com contexto `NT AUTHORITY\\SYSTEM`, liste `C:\\Users\\Administrator\\Desktop` com `dir /a` e leia o arquivo da segunda flag. A extensão pode estar duplicada. Encerre a Lab Machine após validar as três respostas.

Resposta: `795...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
