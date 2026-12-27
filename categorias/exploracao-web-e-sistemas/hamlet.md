# Hamlet

Sala: [Hamlet](https://tryhackme.com/room/hamlet) · Categoria: Challenge

## Reconhecimento

Inicie a Lab Machine e use a Kali local na VPN. Enumere TCP com `nmap -sC -sV -p- <IP>`. Há serviços em 21 (FTP), 80, 501, 8000 e 8080, além do SSH. O FTP permite login anônimo; leia `password-policy.md` e `ufw.status`. A política descreve senhas minúsculas de 12 a 14 caracteres, pista para o acesso ao WebAnno.

### Pergunta 2 - Flag 1

Consulte `curl -s http://<IP>/robots.txt`. A primeira flag aparece nesse arquivo; copie a linha completa, incluindo a numeração dentro das chaves.

Resposta: `THM{1_m...}`

### Pergunta 3 - Flag 2

Converse com `nc <IP> 501`. Procure a charada do coveiro no texto de *Hamlet*, envie o objeto construído pelo enforcador e continue o diálogo até o serviço devolver a segunda flag.

Resposta: `THM{2_o...}`

## WebAnno e acesso inicial

### Pergunta 1 - senha de Michael

O site revela o usuário `ghost` e oferece `hamlet.txt`. Gere candidatos das palavras desse texto, filtre apenas letras minúsculas com 12 a 14 caracteres conforme `password-policy.md` e teste-os com baixa concorrência no login WebAnno da porta 8080. A senha que abre a conta de Michael é a resposta.

Resposta: `vns...`

### Pergunta 4 - Flag 3

Explore usuários e anotações do WebAnno com a conta de Michael. Uma anotação de Ophelia contém credencial reutilizável no FTP; entre com ela, liste o diretório da usuária e leia a terceira flag.

Resposta: `THM{3_i...}`

O serviço da porta 8000 serve arquivos do repositório interno de documentos do WebAnno. Envie um arquivo PHP pela interface de projeto e identifique seu ID de documento. Acesse-o pela porta 8000 em `/repository/project/ID_PROJETO/document/ID_DOCUMENTO/source/ARQUIVO.php`. A execução ocorre no contêiner `web`.

## Root do contêiner e host

### Pergunta 5 - Flag 4

No contêiner `web`, confirme `id` e leia `/stage/flag` pelo PHP enviado. Esse arquivo contém a quarta flag; copie-a antes de tentar a elevação local.

Resposta: `THM{4_t...}`

### Pergunta 6 - Flag 5

No contêiner, enumere SUID. `cat` permite ler `/etc/shadow`; extraia o hash `yescrypt` (`$y$`) de root e tente `john --format=crypt --wordlist=<LISTA> <HASH>`. Com a senha recuperada, use `su root`, confirme `id` e leia `/root/.flag`.

Resposta: `THM{5_m...}`

### Pergunta 7 - Flag 6

Examine os dispositivos de bloco do host visíveis no contêiner com `ls -la /dev`. Monte o dispositivo que contém o sistema do host, por exemplo em `/mnt/host`, e leia o arquivo `root/flag` dessa montagem, não o `/root` do contêiner. Desmonte e encerre a Lab Machine ao terminar.

Resposta: `THM{6_t...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
