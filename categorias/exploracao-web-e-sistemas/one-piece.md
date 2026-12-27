# One Piece

- Sala: [TryHackMe - One Piece](https://tryhackme.com/room/ctfonepiece65)
- Categoria: exploração web e sistemas
- Técnicas: FTP anônimo, esteganografia, enumeração web, cookies, decodificação e escalada local.

## Os quatro Road Poneglyphs

Inicie a Lab Machine e use a Kali local pela VPN. Enumere FTP, SSH e HTTP com `nmap -sV -p- <IP>`. Entre no FTP como `anonymous`, ative o modo binário e liste arquivos ocultos com `ls -al`. Na árvore oculta, baixe a imagem do primeiro Poneglyph e o texto de pista. A imagem aceita extração com `steghide` sem senha.

No HTML da página principal, decodifique o comentário Base32. Ele aponta para a [lista de caminhos do Log Pose](https://github.com/1FreyR/LogPose/blob/master/LogPose.txt). Baixe-a e enumere com as extensões `php,html,txt`:

```bash
gobuster dir -u http://<IP> -w LogPose.txt -x php,html,txt
```

Na ilha descoberta, inspecione CSS, metadados da imagem apontada (`exiftool`) e cadeias em arquivos de imagem (`strings`); a pista real para a próxima ilha está nessa sequência.

Na ilha dos bolos, observe o cookie e a mensagem da página. Envie um POST com o cookie `cookie=CakeForYou` e o campo `text_input=cake` ao caminho encontrado; a resposta traz o segundo Poneglyph. Na ilha seguinte, leia o JavaScript do jogo Brain Teaser para achar o próximo Log Pose. A imagem de Kaido contém um nome de usuário em esteganografia; teste as senhas do `rockyou.txt` com `stegseek kaido.jpeg /usr/share/wordlists/rockyou.txt` para extraí-lo. Use Hydra no formulário da ilha para testar a senha desse usuário, conferindo os nomes dos campos e a mensagem de falha no HTML. A autenticação entrega o terceiro Poneglyph. O último está no caminho `/unspecified`, indicado literalmente pela pista da sala.

Salve somente o conteúdo codificado de cada Poneglyph em `road1.txt` até `road4.txt`, na ordem em que surgem: FTP/esteganografia, ilha dos bolos, autenticação na ilha de Kaido e `/unspecified`. O [decodificador auxiliar](scripts/one_piece_decode.py) aplica Base32, Morse, binário, hexadecimal, Base58 e Base64 e fornece as credenciais SSH:

```bash
python3 scripts/one_piece_decode.py road1.txt road2.txt road3.txt road4.txt
```

## Laugh Tale e privilégio

Entre por SSH e leia `~/laugh_tale.txt`. Enumere SUID com `find / -perm -4000 -type f 2>/dev/null`; `/usr/bin/gomugomunooo_king_kobraaa` é um interpretador Python personalizado com SUID da conta `teach`. Sua opção `-c` permite ler arquivos dessa conta com o UID efetivo, sem depender de uma shell interativa:

```bash
/usr/bin/gomugomunooo_king_kobraaa -c "print(open('/home/teach/luffy_vs_teach.txt').read())"
/usr/bin/gomugomunooo_king_kobraaa -c "print(open('/home/teach/.password.txt').read())"
```

O primeiro arquivo responde à pergunta sobre a luta; a senha do segundo permite trocar para `teach` com `su`.

Nessa conta, `sudo -l` indica permissão para `/usr/local/bin/less`. Verifique o arquivo com `file`, `ls -l` e `lsattr`: o nome imita o paginador, mas é um script que aceita anexação. Acrescente a leitura do arquivo do tesouro ao final e execute o script com `sudo`:

```bash
printf '\ncat /usr/share/mysterious/on3_p1ec3.txt\n' >> /usr/local/bin/less
sudo /usr/local/bin/less
```

O atributo de anexação impede substituir o conteúdo anterior do script, mas permite adicionar a linha executada pelo `sudo`. O arquivo do tesouro contém a resposta final.

Confirme as respostas na plataforma e encerre a Lab Machine. Compare a sequência de exploração com a [análise técnica da sala](https://mhdomer.github.io/posts/TryHackMe-One-Piece-Walkthrough/) e, para a escalada final, com o [write-up do autor](https://medium.com/@1Frey/thm-official-write-up-one-piece-d4dc97a7b63e).

## Tarefa 1, pergunta 1 - Deploy the machine and hoist the sails

Inicie a Lab Machine, espere o IP e confirme que a Kali local alcança o alvo pela VPN. Marque a etapa inicial na sala.

Resposta: sem entrada; clique em **Check**.

## Tarefa 2, pergunta 1 - What is the name of the tree that contains the 1st Road Poneglyph?

No FTP anônimo, use `ls -al` para revelar a árvore oculta. O nome do diretório que contém a imagem do primeiro Poneglyph é o valor pedido. Confirme a imagem baixada com `steghide extract -sf <IMAGEM>`; a extração dispensa senha.

Resposta: `The...`

## Tarefa 2, pergunta 2 - What is the name of the 1st pirate you meet navigating the Apache Sea?

Decodifique o comentário Base32 no HTML inicial, enumere com a lista Log Pose e abra o primeiro caminho de ilha encontrado. Leia o título, o texto visível e o HTML da página; anote o primeiro pirata apresentado ali.

Resposta: `Don...`

## Tarefa 2, pergunta 3 - What is the name of the 2nd island you reach navigating the Apache Sea?

Siga o Log Pose da primeira ilha. Se a pista estiver em imagem, confira CSS, metadados com `exiftool` e cadeias com `strings`. Abra o caminho resultante e leia o nome da segunda ilha no título da página.

Resposta: `Who...`

## Tarefa 2, pergunta 4 - What is the name of the friend you meet navigating the Apache Sea?

Na ilha dos bolos, compare o texto da página com o cookie recebido. Faça o POST abaixo; a resposta apresenta o personagem encontrado e o segundo Poneglyph. Registre o nome mostrado pela aplicação e salve somente o trecho codificado do Poneglyph em `road2.txt`.

```bash
curl -s -b 'cookie=CakeForYou' -d 'text_input=cake' 'http://<IP>/wh0l3_c4k3.php'
```

Resposta: `Bug...`

## Tarefa 2, pergunta 5 - What is the name of the 2nd Emperor you meet navigating the Apache Sea?

Leia `/buggy_games/brain_teaser.js` para obter o próximo Log Pose. Abra a ilha indicada e confira o texto e a imagem do imperador antes de extrair o nome de usuário com `stegseek`. O nome exibido nessa etapa responde à pergunta.

Resposta: `Kai...`

## Tarefa 2, pergunta 6 - What is the hidden message of the 4 Road Poneglyphs?

Após autenticar na ilha de Kaido, salve o terceiro Poneglyph em `road3.txt`. Busque o quarto em `/unspecified` e salve seu conteúdo codificado em `road4.txt`. O primeiro Poneglyph, extraído da imagem do FTP, deve estar em `road1.txt`. Execute o [decodificador](scripts/one_piece_decode.py) na ordem indicada acima; a mensagem final fornece as credenciais SSH.

Resposta: `M0n...`

## Tarefa 3, pergunta 1 - Who is on Laugh Tale at the same time as Luffy?

Entre por SSH com as credenciais decodificadas e leia `~/laugh_tale.txt`. O arquivo identifica quem está junto de Luffy; use o nome do texto, em vez de deduzir pela história do anime.

Resposta: `Mar...`

## Tarefa 3, pergunta 2 - What allowed Luffy to win the fight?

Use o interpretador Python SUID encontrado pela enumeração para acessar a conta intermediária. Leia `luffy_vs_teach.txt` no diretório pessoal dessa conta e extraia a razão da vitória descrita na frase.

Resposta: `Wil...`

## Tarefa 3, pergunta 3 - What is the One Piece?

Depois de usar a senha de `.password.txt` e a regra `sudo` do script `/usr/local/bin/less` conforme o procedimento acima, leia o arquivo do tesouro e envie exatamente seu conteúdo. Encerre a Lab Machine ao terminar.

Resposta: `S3c...`

## Arquivos auxiliares

- [one_piece_decode.py](scripts/one_piece_decode.py): junta os quatro Poneglyphs e decodifica as seis camadas até a mensagem usada no SSH.
