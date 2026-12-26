# Tokyo Ghoul

- Sala: [TryHackMe — Tokyo Ghoul](https://tryhackme.com/room/tokyoghoul666)
- Categoria: exploração web e sistemas
- Técnicas: FTP anônimo, análise de binário, steghide, Morse, LFI, John e escape de Python.

## Pistas iniciais

Inicie somente a Lab Machine e use a Kali local pela VPN. `nmap -sC -sV -p- <IP>` revela FTP, SSH e HTTP. Siga o link da página inicial e leia o código-fonte HTML da sala de Jason: o comentário orienta a procurar no FTP anônimo. No FTP, baixe o executável `need_to_talk` e a imagem `rize_and_kaneki.jpg`. `strings need_to_talk` revela a palavra exigida pelo programa; execute-o para obter a senha de extração da imagem. Use `steghide extract -sf rize_and_kaneki.jpg` e leia o texto recuperado.

## Do texto à conta SSH

O texto da imagem passa por três camadas: Morse, hexadecimal e Base64. O resultado é o nome de um diretório do site. Enumere esse diretório para encontrar a aplicação `claim`. O parâmetro `view` permite leitura local; teste `/etc/passwd` com caracteres de travessia codificados em URL quando a forma literal for bloqueada. Extraia o hash da conta indicada e teste uma wordlist com John. Entre por SSH e leia `~/user.txt`.

## Root

Com a conta SSH, `sudo -l` mostra permissão para executar `jail.py` como root. Leia o script antes: ele bloqueia palavras específicas por busca de substring, mas depois chama `exec` sobre a entrada. Monte as palavras proibidas em tempo de execução, por exemplo invertendo strings, e use `getattr` para obter `__import__`, importar `os` e chamar `system` para ler `/root/root.txt`. O problema é a filtragem textual de código executado com privilégio elevado.

Nesta rodada, as respostas chegaram a 100%; a flag de usuário e a permissão sudo foram conferidas na VM. A cadeia restante foi conferida com uma [análise da sala](https://nisforrnicholas.github.io/tryhackme/tokyo_ghoul/). A Lab Machine foi encerrada após a conclusão.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | leitura | Sem resposta; clique em **Check** |
| 1 | 2 | máquina | Sem resposta; clique em **Check** |
| 2 | 1 | varredura Nmap | Sem resposta; clique em **Check** |
| 2 | 2 | portas abertas | `...` |
| 2 | 3 | sistema operacional | `Ubu...` |
| 3 | 1 | página com a nota | `jas...` |
| 3 | 2 | chave do executável Rize | `kam...` |
| 3 | 3 | obter a outra nota | Sem resposta; clique em **Check** |
| 4 | 1 | significado da mensagem | `d1r...` |
| 4 | 2 | procurar fraqueza | Sem resposta; clique em **Check** |
| 4 | 3 | quebrar o achado | Sem resposta; clique em **Check** |
| 4 | 4 | usuário de Rize | `kam...` |
| 4 | 5 | senha de Rize | `pas...` |
| 5 | 1 | user.txt | `e62...` |
| 5 | 2 | root.txt | `9d7...` |
| 6 | 1 | agradecimento | Sem resposta; clique em **Check** |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
