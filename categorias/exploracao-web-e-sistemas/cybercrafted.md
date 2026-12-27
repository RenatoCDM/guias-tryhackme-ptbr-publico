# CyberCrafted

[Sala na TryHackMe](https://tryhackme.com/room/cybercrafted) · Challenge · enumeração de hosts, SQL injection, Minecraft e GNU Screen

Inicie apenas a Lab Machine e use a Kali local na VPN da TryHackMe. Faça um scan completo de portas com `nmap -sC -sV -p- <IP>` e associe o domínio `cybercrafted.thm` ao IP. O serviço na porta mais alta é o de jogo. Inspecione o HTML do site principal: um comentário aponta para subdomínios. Enumere os virtual hosts com uma wordlist de nomes e o cabeçalho `Host`, usando `ffuf -u http://cybercrafted.thm/ -H 'Host: FUZZ.cybercrafted.thm' -w <WORDLIST> -fs <TAMANHO_PADRAO>`. Adicione os hosts encontrados ao arquivo local de resolução.

### Tarefa 1, pergunta 1 - preparar a máquina

Confirme que a Lab Machine mostrou seu IP e que a Kali alcança esse endereço pela VPN. A primeira tarefa só pede confirmação.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 2, pergunta 1 - portas abertas

Conte as linhas `open` do scan completo `-p-`. Verifique o resultado antes de assumir a quantidade, pois o serviço de jogo usa porta alta.

Resposta: `...`

### Tarefa 2, pergunta 2 - serviço na porta mais alta

Na saída do Nmap, encontre o maior número de porta aberta e leia o nome do protocolo ou serviço exibido nessa linha.

Resposta: `min...`

### Tarefa 2, pergunta 3 - subdomínios em ordem alfabética

Execute o `ffuf` com o cabeçalho `Host`, descarte respostas de tamanho padrão e abra cada host retornado para confirmar conteúdo diferente. Ordene os nomes encontrados alfabeticamente no formato solicitado pela pergunta.

Resposta: `adm...`

## Entrada pelo site

Examine o subdomínio da loja e busque páginas PHP. Identifique a página que contém o campo de busca e anote seu caminho para a pergunta; esse campo aceita injeção SQL. Teste primeiro uma expressão booleana e compare as respostas; depois capture a requisição POST e use `sqlmap -r <REQUISICAO> --batch --dump` para enumerar a tabela administrativa. Ela contém o usuário administrador, um hash SHA-1 e a flag web. Salve o hash e tente uma wordlist com `hashcat -m 100` ou John antes de entrar no painel de administração.

### Tarefa 2, pergunta 4 - página vulnerável

No subdomínio da loja, enumere arquivos PHP, abra a página com campo de busca e compare a resposta de uma entrada normal com uma expressão booleana SQL. Copie o nome da página que aceita o parâmetro vulnerável.

Resposta: `sea...`

### Tarefa 2, pergunta 5 - usuário administrador

Capture o POST da busca e execute `sqlmap -r <REQUISICAO> --batch --dump`. No dump da tabela administrativa, copie o nome da conta de administrador, sem usar o hash como resposta.

Resposta: `xXU...`

### Tarefa 2, pergunta 6 - flag web

Na mesma tabela retornada pelo `sqlmap`, localize a coluna ou registro da flag web. Copie o valor completo do dump e confira seu prefixo.

Resposta: `THM{bbe...}`

O painel oferece execução de comandos. Confirme o usuário do processo e enumere os diretórios de usuários. Uma chave SSH privada legível permite entrar como o usuário associado; use `ssh2john.py` e John se a chave tiver senha. Em `/opt`, localize o diretório do serviço de jogo, leia a flag do servidor e examine os plugins. Um log de autenticação de um plugin expõe uma credencial reutilizada por outra conta local. Troque para essa conta e leia a flag de usuário.

### Tarefa 2, pergunta 7 - flag do servidor Minecraft

Após recuperar a senha do hash SHA-1 e entrar no painel, valide a execução de comandos com `id`. Localize em `/opt` o diretório do servidor Minecraft, liste seus arquivos e leia a flag guardada nele.

Resposta: `THM{ba9...}`

### Tarefa 2, pergunta 8 - plugin suspeito

No diretório do servidor, liste os plugins instalados e examine seus arquivos e logs de autenticação. O plugin cujo log expõe uma credencial é o nome pedido nesta pergunta.

Resposta: `Log...`

### Tarefa 2, pergunta 9 - flag de usuário

Leia a credencial do log do plugin, use-a para trocar para a conta local correspondente e confirme `whoami`. Localize e leia a flag dessa conta em sua casa.

Resposta: `THM{b4a...}`

## Elevação

Execute `sudo -l` como a conta local. A regra permite reanexar uma sessão GNU Screen com privilégios de root. Entre apenas na sessão autorizada e abra uma nova janela com `Ctrl+a`, `c`; confirme `id` antes de consultar `/root/root.txt`. Encerre a Lab Machine ao concluir.

### Tarefa 2, pergunta 10 - flag root

Confirme a regra de `sudo -l`, reanexe a sessão Screen autorizada, abra uma nova janela e execute `id`. Com UID root confirmado, leia `cat /root/root.txt` e copie a flag integral.

Resposta: `THM{8bb...}`

### Tarefa 3, pergunta 1 - encerramento

Depois de conferir as dez respostas da tarefa 2, encerre a Lab Machine no painel da sala. Esta tarefa só pede confirmação.

Resposta: Sem resposta; clique em **Check**.

O guia descreve a cadeia; os valores das flags, credenciais e respostas finais ficam para a execução no laboratório.

## Referência complementar

- [Análise da cadeia CyberCrafted](https://medium.com/@rayenhafsawy/cybercrafted-tryhackme-writeup-with-flags-9ff7573218b4) — virtual hosts, SQLi, chave SSH, plugin e Screen.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
