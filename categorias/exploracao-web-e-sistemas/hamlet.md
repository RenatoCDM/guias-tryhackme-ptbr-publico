# Hamlet

Sala: [Hamlet](https://tryhackme.com/room/hamlet) · Categoria: Challenge

## Reconhecimento

1. Inicie a Lab Machine e use a Kali local na VPN. Enumere TCP com `nmap -sC -sV -p- IP`. Há serviços em 21 (FTP), 80, 501, 8000 e 8080, além do SSH.
2. Em `http://IP/robots.txt`, procure a primeira flag. O FTP permite login anônimo; leia `password-policy.md` e `ufw.status`. A política descreve senhas minúsculas de 12 a 14 caracteres, pista para o acesso ao WebAnno.
3. Converse com o serviço da porta 501 via `nc IP 501`. A resposta à charada do coveiro de *Hamlet* envolve o objeto construído pelo enforcador; continue o diálogo para obter a segunda flag.

## WebAnno e acesso inicial

4. O site revela o usuário `ghost` e oferece o texto `hamlet.txt`. Gere candidatos a senha a partir das palavras do texto, filtrando tamanho e letras minúsculas conforme a política do FTP. Teste-os com baixa concorrência contra o WebAnno na porta 8080. A resposta correta abre uma conta com privilégios de administração.
5. Explore usuários e anotações do WebAnno. Uma anotação de Ophelia contém credencial reutilizável no FTP; a terceira flag está no diretório dela.
6. O serviço da porta 8000 serve arquivos do repositório interno de documentos do WebAnno. Envie um arquivo PHP pela interface de projeto e identifique seu ID de documento. Acesse-o pela porta 8000 em `/repository/project/ID_PROJETO/document/ID_DOCUMENTO/source/ARQUIVO.php`. A execução ocorre no contêiner `web`.

## Root do contêiner e host

7. No contêiner, enumere SUID. `cat` possui privilégio que permite ler `/etc/shadow`; extraia o hash `yescrypt` (`$y$`) de root e tente `john --format=crypt --wordlist=... HASH`. Com a senha, acesse root no contêiner. As quarta e quinta flags estão em `/stage/flag` e `/root/.flag`.
8. Examine os dispositivos de bloco do host visíveis no contêiner. A configuração permite montar o sistema de arquivos do host, por exemplo em `/mnt/host`, e localizar a sexta flag em `/root/flag`. Confira o dispositivo correto com `ls -la /dev` antes de montar. Desmonte e encerre a Lab Machine ao terminar.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Michael | `vns...` |
| - | 2 | Flag 1 | `THM{1_m...}` |
| - | 3 | Flag 2 | `THM{2_o...}` |
| - | 4 | Flag 3 | `THM{3_i...}` |
| - | 5 | Flag 4 | `THM{4_t...}` |
| - | 6 | Flag 5 | `THM{5_m...}` |
| - | 7 | Flag 6 | `THM{6_t...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
