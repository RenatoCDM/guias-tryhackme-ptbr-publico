# Retro

Sala: [Retro](https://tryhackme.com/room/retro) · Categoria: Challenge

## Caminho de resolução

1. Inicie somente a Lab Machine e acesse pela Kali local via VPN. A máquina não responde a ICMP: use `nmap -Pn -sC -sV -p- IP`.
2. Enumere diretórios do IIS com `gobuster` ou `ffuf`; o caminho encontrado contém um blog WordPress. Examine posts, comentários e autores antes de tentar adivinhar senhas.
3. Um comentário em *Ready Player One* revela uma senha associada ao autor. Teste-a no painel WordPress e no RDP exposto. No desktop do usuário, procure o arquivo da primeira flag; confira também extensões duplas.
4. Para o segundo acesso, há duas rotas documentadas. Pela interface gráfica, o arquivo `hhupd.exe` aponta para CVE-2019-1388 e seu fluxo de certificado/UAC. Pela rota sem interface, acesso de administrador ao WordPress permite editar um arquivo de tema PHP, obter execução como identidade do IIS e avaliar `whoami /priv` para uma técnica de impersonação apropriada à versão do Windows. Outra rota explora CVE-2017-0213, desde que a versão e a arquitetura correspondam.
5. Com contexto `NT AUTHORITY\\SYSTEM`, liste `C:\\Users\\Administrator\\Desktop` usando `dir /a` e leia o arquivo da segunda flag. A extensão pode aparecer duplicada; não conclua que o arquivo falta apenas porque `root.txt` não existe.
6. Encerre a VM após validar as três perguntas.

## Validação desta execução

As três respostas foram aceitas e a sala marcou 100%; o modal de conclusão informou **0 pontos ganhos**. A exploração da VM não foi reexecutada nesta sessão. O roteiro foi conferido com as análises de [Steflan Security](https://steflan-security.com/tryhackme-retro-walkthrough/), [BobTheSkull](https://bobtheskull.org/writeups/thm/rooms/retro/retro/) e [Classroom](https://classroom.anir0y.in/post/thm-room-retro/). As flags e credenciais não são reproduzidas aqui.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Diretório oculto do site | `/re...` |
| - | 2 | user.txt | `3b9...` |
| - | 3 | root.txt | `795...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
