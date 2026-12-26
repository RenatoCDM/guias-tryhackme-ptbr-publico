# Biohazard

Guia da sala [Biohazard](https://tryhackme.com/room/biohazard). Conecte a Kali local à VPN, inicie somente a Lab Machine e substitua `<IP>` pelo endereço exibido. A sala combina exploração web em forma de quebra-cabeça, decodificações em camadas, esteganografia, FTP, SSH e elevação de privilégios. Guarde cada item e fragmento na ordem em que foi encontrado; o guia não publica flags nem senhas completas.

## 1. Mansão e inventário

```bash
nmap -Pn -n -sV -p 21,22,80 <IP>
curl -s http://<IP>/
curl -s http://<IP>/artRoom/MansionMap.html
```

Leia o HTML, inclusive comentários e links, de cada cômodo. O mapa mostra os caminhos da mansão. Comece pelo salão, sala de jantar, sala de chá e sala de arte. Colete o item de abertura da sala de chá e o emblema na sala de jantar. Um comentário em Base64 aponta para outro cômodo; outro, em ROT13, explica como encontrar a joia azul. Use `base64 -d` e `tr 'A-Za-z' 'N-ZA-Mn-za-m'` para conferir as mensagens.

Quando a página pedir uma chave, envie o item correspondente no formulário e siga os links liberados. O formulário usa `door_flag`; os encaixes de emblema usam `emblem_slot`. A sala do bar guarda a partitura e o emblema dourado. Coloque o emblema comum no encaixe do bar e o dourado no encaixe da sala de jantar. O primeiro retorna a chave de uma cifra de Vigenère; decifre com ela a mensagem devolvida pelo segundo. Essa mensagem revela onde buscar a chave do escudo.

## 2. Quatro peças do brasão

Procure anotações na galeria e na sala da estátua do tigre. Depois de obter a chave do escudo, abra a sala das armaduras e o sótão para encontrar as duas anotações restantes. Cada `crest` indica quantas camadas de codificação possui e o tamanho esperado do resultado. Isso permite testar a ordem das operações:

| Peça | Decodificações |
| --- | --- |
| 1 | Base64, depois Base32 |
| 2 | Base32, depois Base58 |
| 3 | Base64, grupos binários para caracteres hexadecimais, depois hexadecimal para ASCII |
| 4 | Base58, depois hexadecimal para ASCII |

Não decodifique individualmente os quatro fragmentos finais como se fossem senhas. Concatene-os na ordem numérica e só então faça Base64. O texto resultante fornece usuário e senha do FTP. Para Base58, use uma implementação que preserve zeros iniciais e compare o comprimento com a dica do arquivo.

## 3. Arquivos do FTP e chave do capacete

Entre no FTP com as credenciais recuperadas e baixe o bilhete, o arquivo GPG e as três imagens. Trabalhe em um diretório temporário, separado das outras salas.

```bash
ftp <IP>
steghide extract -sf 001-key.jpg -p ''
strings 002-key.jpg | less
unzip 003-key.jpg -d extraido-003
```

A primeira imagem contém um texto oculto com senha vazia; a segunda mostra outro fragmento em `strings`; a terceira embute um ZIP. Una os três fragmentos na ordem dos nomes e decodifique o Base64 resultante. Use a frase obtida como senha do arquivo GPG para recuperar a chave do capacete:

```bash
gpg --batch --pinentry-mode loopback --passphrase '<FRASE_RECUPERADA>' --decrypt helmet_key.txt.gpg
```

## 4. Casa dos guardas e acesso ao sistema

O bilhete do FTP indica o armário escondido. Destranque a página com a chave do capacete, examine seus links e código fonte e recupere os documentos que explicam o acesso SSH. As pistas de usuário e senha estão separadas; leia ambas antes de tentar o login. Na sessão SSH, procure a prova do usuário e enumere permissões com `sudo -l`, arquivos em `/home` e scripts acessíveis. Siga a relação entre o usuário comprometido e o processo autorizado para alcançar a prova de root; confirme cada mudança com `id`.

Responda às perguntas conforme coleta as provas, confira 100%, termine a Lab Machine e exclua imagens, ZIP, textos e artefatos temporários baixados para a análise.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| 1 | 1 | iniciar máquina | Sem resposta; clique em **Check** |
| 1 | 2 | portas abertas | `...` |
| 1 | 3 | nome da equipe | `STA...` |
| 2 | 1 | emblema | `emb...` |
| 2 | 2 | gazua | `loc...` |
| 2 | 3 | partitura | `mus...` |
| 2 | 4 | emblema dourado | `gol...` |
| 2 | 5 | chave escudo | `shi...` |
| 2 | 6 | gema azul | `blu...` |
| 2 | 7 | usuário FTP | `hun...` |
| 2 | 8 | senha FTP | `you...` |
| 3 | 1 | diretório oculto | `/hi...` |
| 3 | 2 | senha do arquivo criptografado | `pla...` |
| 3 | 3 | chave capacete | `hel...` |
| 4 | 1 | usuário SSH | `umb...` |
| 4 | 2 | senha SSH | `T_v...` |
| 4 | 3 | líder STARS Bravo | `Enr...` |
| 5 | 1 | localização de Chris | `jai...` |
| 5 | 2 | traidor | `wea...` |
| 5 | 3 | senha do traidor | `sta...` |
| 5 | 4 | forma definitiva | `Tyr...` |
| 5 | 5 | flag root | `3c5...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
