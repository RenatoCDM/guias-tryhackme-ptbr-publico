# CyberCrafted

[Sala na TryHackMe](https://tryhackme.com/room/cybercrafted) · Challenge · enumeração de hosts, SQL injection, Minecraft e GNU Screen

Inicie apenas a Lab Machine e use a Kali local na VPN da TryHackMe. Faça um scan completo de portas com `nmap -sC -sV -p- <IP>` e associe o domínio `cybercrafted.thm` ao IP. O serviço na porta mais alta é o de jogo. Inspecione o HTML do site principal: um comentário aponta para subdomínios. Enumere os virtual hosts com uma wordlist de nomes e o cabeçalho `Host`, usando `ffuf -u http://cybercrafted.thm/ -H 'Host: FUZZ.cybercrafted.thm' -w <WORDLIST> -fs <TAMANHO_PADRAO>`. Adicione os hosts encontrados ao arquivo local de resolução.

## Entrada pelo site

Examine o subdomínio da loja e busque páginas PHP. Identifique a página que contém o campo de busca e anote seu caminho para a pergunta; esse campo aceita injeção SQL. Teste primeiro uma expressão booleana e compare as respostas; depois capture a requisição POST e use `sqlmap -r <REQUISICAO> --batch --dump` para enumerar a tabela administrativa. Ela contém o usuário administrador, um hash SHA-1 e a flag web. Salve o hash e tente uma wordlist com `hashcat -m 100` ou John antes de entrar no painel de administração.

O painel oferece execução de comandos. Confirme o usuário do processo e enumere os diretórios de usuários. Uma chave SSH privada legível permite entrar como o usuário associado; use `ssh2john.py` e John se a chave tiver senha. Em `/opt`, localize o diretório do serviço de jogo, leia a flag do servidor e examine os plugins. Um log de autenticação de um plugin expõe uma credencial reutilizada por outra conta local. Troque para essa conta e leia a flag de usuário.

## Elevação

Execute `sudo -l` como a conta local. A regra permite reanexar uma sessão GNU Screen com privilégios de root. Entre apenas na sessão autorizada e abra uma nova janela com `Ctrl+a`, `c`; confirme `id` antes de consultar `/root/root.txt`. Encerre a Lab Machine ao concluir.

O guia descreve a cadeia; os valores das flags, credenciais e respostas finais ficam para a execução no laboratório.

## Referência complementar

- [Análise da cadeia CyberCrafted](https://medium.com/@rayenhafsawy/cybercrafted-tryhackme-writeup-with-flags-9ff7573218b4) — virtual hosts, SQLi, chave SSH, plugin e Screen.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | preparar a máquina | Sem resposta; clique em **Check** |
| 2 | 1 | portas abertas | `...` |
| 2 | 2 | serviço na porta mais alta | `min...` |
| 2 | 3 | subdomínios em ordem alfabética | `adm...` |
| 2 | 4 | página vulnerável | `sea...` |
| 2 | 5 | usuário administrador | `xXU...` |
| 2 | 6 | flag web | `THM{bbe...}` |
| 2 | 7 | flag do servidor Minecraft | `THM{ba9...}` |
| 2 | 8 | plugin suspeito | `Log...` |
| 2 | 9 | flag de usuário | `THM{b4a...}` |
| 2 | 10 | flag root | `THM{8bb...}` |
| 3 | 1 | encerramento | Sem resposta; clique em **Check** |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
