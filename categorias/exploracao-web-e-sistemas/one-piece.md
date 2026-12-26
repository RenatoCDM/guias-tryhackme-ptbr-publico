# One Piece

- Sala: [TryHackMe — One Piece](https://tryhackme.com/room/ctfonepiece65)
- Categoria: exploração web e sistemas
- Técnicas: FTP anônimo, esteganografia, enumeração web, cookies, decodificação e escalada local.

## Os quatro Road Poneglyphs

Inicie a Lab Machine e use a Kali local pela VPN. Enumere FTP, SSH e HTTP com `nmap -sV -p- <IP>`. Entre no FTP como `anonymous`, ative o modo binário e liste arquivos ocultos com `ls -al`. Na árvore oculta, baixe a imagem do primeiro Poneglyph e o texto de pista. A imagem aceita extração com `steghide` sem senha.

No HTML da página principal, decodifique o comentário Base32. Ele aponta para uma lista de caminhos do Log Pose. Enumere com essa lista e as extensões `php,html,txt`. Na ilha descoberta, inspecione CSS, metadados da imagem apontada (`exiftool`) e cadeias em arquivos de imagem (`strings`); a pista real para a próxima ilha está nessa sequência.

Na ilha dos bolos, observe o cookie e a mensagem da página. Envie um POST com o valor do cookie que concede bolo e o campo `text_input=cake`; a resposta traz o segundo Poneglyph. Na ilha seguinte, leia o JavaScript do jogo Brain Teaser para achar o próximo Log Pose. A imagem de Kaido contém credenciais em esteganografia; teste a senha com `stegseek` e uma wordlist antes de autenticar no formulário. O último Poneglyph está em um caminho cuja grafia é sugerida literalmente como localização “não especificada”.

Reúna os quatro textos na ordem da jornada e decodifique em camadas: Base32, Morse, binário, hexadecimal, Base58 e Base64. O resultado fornece credenciais SSH. Não inclua os Poneglyphs nem as credenciais no guia publicado.

## Laugh Tale e privilégio

Entre por SSH e leia as notas do usuário. Enumere SUID com `find / -perm -4000 -type f 2>/dev/null`; há um interpretador Python personalizado com SUID de outra conta. Sua opção `-c` permite executar `os.execl('/bin/sh','sh','-p')` e obter uma shell com o UID efetivo. Nessa conta, `sudo -l` indica permissão para `/usr/local/bin/less`. Abra um arquivo com esse comando via sudo e use o escape `!/bin/bash` do `less` para obter a shell de root. Procure o arquivo do tesouro em `/usr/share/mysterious/`.

Confirme as respostas na plataforma e encerre a Lab Machine. Nesta rodada, as respostas foram aceitas; a cadeia técnica acima foi conferida com a [análise detalhada da sala](https://mhdomer.github.io/posts/TryHackMe-One-Piece-Walkthrough/), sem reexecutar cada etapa de exploração.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | Deploy the machine and hoist the sails | Pendente |
| 2 | 1 | What is the name of the tree that contains the 1st Road Poneglyph? | Pendente |
| 2 | 2 | What is the name of the 1st pirate you meet navigating the Apache Sea? | Pendente |
| 2 | 3 | What is the name of the 2nd island you reach navigating the Apache Sea? | Pendente |
| 2 | 4 | What is the name of the friend you meet navigating the Apache Sea? | Pendente |
| 2 | 5 | What is the name of the 2nd Emperor you meet navigating the Apache Sea? | Pendente |
| 2 | 6 | What is the hidden message of the 4 Road Poneglyphs? | Pendente |
| 3 | 1 | Who is on Laugh Tale at the same time as Luffy? | Pendente |
| 3 | 2 | What allowed Luffy to win the fight? | Pendente |
| 3 | 3 | What is the One Piece? | Pendente |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
