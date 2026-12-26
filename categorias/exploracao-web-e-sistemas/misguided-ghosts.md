# Misguided Ghosts

Sala: [Misguided Ghosts](https://tryhackme.com/room/misguidedghosts) · Categoria: Challenge

## Do PCAP ao painel administrativo

1. Enumere portas com `nmap -Pn -p- IP`. O FTP aceita acesso anônimo; baixe os arquivos de `pub` e analise `trace.pcapng` com `tshark -Y 'tcp.flags.syn==1 && tcp.flags.ack==0'`. Anote a sequência de cinco portas de destino em ordem.
2. Envie conexões rápidas às cinco portas, por exemplo com `nc -z -w1 IP PORTA` e um intervalo curto. Confira o serviço HTTPS que passa a responder em `8080` e leia o certificado para identificar usuário e hostname.
3. Entre na aplicação com as credenciais simples sugeridas pelo próprio ambiente. O formulário de postagem filtra caracteres antes de fazer unescape de entidades HTML e remove a palavra `script` apenas uma vez. Monte um XSS armazenado que contorne essas transformações e capture a sessão administrativa quando a postagem for visualizada.
4. Com a sessão de administrador, examine `/photos`. O parâmetro `image` é concatenado a um comando de shell; teste com `id`. A aplicação remove espaços, então use `${IFS}` quando um comando precisar deles. Obtenha execução no contêiner e enumere montagens e arquivos da aplicação.

## Do contêiner ao host

5. Nas notas montadas do host, examine a chave RSA cifrada e a pista para recuperar a cifra. Decifre a chave preservando caracteres não alfabéticos, ajuste as permissões e use SSH para entrar como o primeiro usuário do host.
6. Procure serviços escutando apenas em `127.0.0.1`, especialmente SMB. Encaminhe a porta pelo SSH, leia o compartilhamento local e teste a lista de senhas recuperada somente para a conta indicada nas pistas. A flag de usuário está no diretório dessa conta.
7. Examine processos e sockets Unix. O servidor `tmux` de root usa um socket em `/opt` com permissão de escrita para um grupo do qual o usuário faz parte. Conecte-se com `tmux -S SOCKET` ou crie uma sessão destacada para ler `/root/root.txt`. Remova arquivos temporários e encerre túneis e listeners.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | What is the user flag? | `{d0...` |
| - | 2 | What is the root flag? | `{p1...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
