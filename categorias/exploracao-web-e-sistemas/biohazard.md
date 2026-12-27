# Biohazard

Guia da sala [Biohazard](https://tryhackme.com/room/biohazard). Conecte a Kali local à VPN, inicie somente a Lab Machine e substitua `<IP>` pelo endereço exibido. A sala combina exploração web em forma de quebra-cabeça, decodificações em camadas, esteganografia, FTP, SSH e elevação de privilégios. Guarde cada item e fragmento na ordem em que foi encontrado; o guia não publica flags nem senhas completas.

## 1. Mansão e inventário

```bash
nmap -Pn -n -sV -p 21,22,80 <IP>
curl -s http://<IP>/
curl -s http://<IP>/artRoom/MansionMap.html
```

### Tarefa 1, pergunta 1 - iniciar máquina

Confirme que a Lab Machine está ativa e que o IP da instância foi exibido; a pergunta é uma etapa de confirmação.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 1, pergunta 2 - portas abertas

Conte as linhas `open` no resultado do Nmap acima. Verifique os serviços FTP, SSH e HTTP antes de registrar a quantidade.

Resposta: `...`

### Tarefa 1, pergunta 3 - nome da equipe

Leia o texto da página inicial e o mapa da mansão; o nome da equipe aparece na história, em maiúsculas. Copie a sigla tal como exibida.

Resposta: `STA...`

Leia o HTML, inclusive comentários e links, de cada cômodo. O mapa mostra os caminhos da mansão. Comece pelo salão, sala de jantar, sala de chá e sala de arte. Colete o item de abertura da sala de chá e o emblema na sala de jantar. Um comentário em Base64 aponta para outro cômodo; outro, em ROT13, explica como encontrar a joia azul. Use `base64 -d` e `tr 'A-Za-z' 'N-ZA-Mn-za-m'` para conferir as mensagens.

Quando a página pedir uma chave, envie o item correspondente no formulário e siga os links liberados. O formulário usa `door_flag`; os encaixes de emblema usam `emblem_slot`. A sala do bar guarda a partitura e o emblema dourado. Coloque o emblema comum no encaixe do bar e o dourado no encaixe da sala de jantar. O primeiro retorna a chave de uma cifra de Vigenère; decifre com ela a mensagem devolvida pelo segundo. Essa mensagem revela onde buscar a chave do escudo.

### Tarefa 2, pergunta 1 - emblema

Na sala de jantar, examine o HTML e os objetos clicáveis. Copie o valor do emblema comum mostrado nessa página e use-o no `emblem_slot` do bar para validar o item.

Resposta: `emb...`

### Tarefa 2, pergunta 2 - gazua

Abra a sala de chá indicada pelo mapa, leia seus comentários HTML e colete o item usado para destrancar uma das portas da mansão. Valide a gazua no formulário `door_flag`.

Resposta: `loc...`

### Tarefa 2, pergunta 3 - partitura

Depois de abrir o bar, examine seus links e o código-fonte. A partitura aparece como item nessa sala; anote o valor exibido antes de prosseguir para os encaixes.

Resposta: `mus...`

### Tarefa 2, pergunta 4 - emblema dourado

Na mesma sala do bar, recolha o emblema dourado e envie seu valor ao `emblem_slot` da sala de jantar. A resposta do formulário confirma que é o emblema correto.

Resposta: `gol...`

### Tarefa 2, pergunta 5 - chave escudo

Use o emblema comum no bar para obter a chave de Vigenère. Aplique-a à mensagem retornada pelo emblema dourado na sala de jantar. Siga o local indicado pelo texto decifrado e leia ali a chave do escudo.

Resposta: `shi...`

### Tarefa 2, pergunta 6 - gema azul

Decodifique o comentário em ROT13 do cômodo que menciona a joia azul (`tr 'A-Za-z' 'N-ZA-Mn-za-m'`). Siga a instrução decifrada e abra a área correspondente para copiar o nome da gema.

Resposta: `blu...`

## 2. Quatro peças do brasão

Procure anotações na galeria e na sala da estátua do tigre. Depois de obter a chave do escudo, abra a sala das armaduras e o sótão para encontrar as duas anotações restantes. Cada `crest` indica quantas camadas de codificação possui e o tamanho esperado do resultado. Isso permite testar a ordem das operações:

| Peça | Decodificações |
| --- | --- |
| 1 | Base64, depois Base32 |
| 2 | Base32, depois Base58 |
| 3 | Base64, grupos binários para caracteres hexadecimais, depois hexadecimal para ASCII |
| 4 | Base58, depois hexadecimal para ASCII |

Não decodifique individualmente os quatro fragmentos finais como se fossem senhas. Concatene-os na ordem numérica e só então faça Base64. O texto resultante fornece usuário e senha do FTP. Para Base58, use uma implementação que preserve zeros iniciais e compare o comprimento com a dica do arquivo.

### Tarefa 2, pergunta 7 - usuário FTP

Decodifique cada uma das quatro peças conforme a tabela acima, confira os comprimentos esperados, concatene os fragmentos na ordem numérica e aplique Base64 ao conjunto. A saída identifica primeiro o usuário FTP; valide-o abrindo a conexão `ftp <IP>`.

Resposta: `hun...`

### Tarefa 2, pergunta 8 - senha FTP

Na mesma saída decodificada, copie a senha correspondente ao usuário. Confirme o par com login FTP antes de baixar os arquivos.

Resposta: `you...`

## 3. Arquivos do FTP e chave do capacete

Entre no FTP com as credenciais recuperadas e baixe o bilhete, o arquivo GPG e as três imagens. Trabalhe em um diretório temporário, separado das outras salas.

```bash
ftp <IP>
steghide extract -sf 001-key.jpg -p ''
strings 002-key.jpg | less
unzip 003-key.jpg -d extraido-003
```

A primeira imagem contém um texto oculto com senha vazia; a segunda mostra outro fragmento em `strings`; a terceira embute um ZIP. Una os três fragmentos na ordem dos nomes e decodifique o Base64 resultante. Use a frase obtida como senha do arquivo GPG para recuperar a chave do capacete:

### Tarefa 3, pergunta 1 - diretório oculto

Leia o bilhete baixado do FTP e procure a indicação de armário escondido. Verifique no site o caminho citado pelo bilhete e anote a rota relativa, incluindo a barra inicial.

Resposta: `/hi...`

### Tarefa 3, pergunta 2 - senha do arquivo criptografado

Extraia um fragmento de cada imagem com os comandos acima, una-os na ordem `001`, `002`, `003` e decodifique o Base64. O texto resultante é a frase de abertura do arquivo GPG; use-a no comando abaixo para validar.

Resposta: `pla...`

```bash
gpg --batch --pinentry-mode loopback --passphrase '<FRASE_RECUPERADA>' --decrypt helmet_key.txt.gpg
```

### Tarefa 3, pergunta 3 - chave capacete

Copie a chave emitida pelo GPG após a decodificação bem-sucedida. Teste-a no formulário da página do armário indicada pelo bilhete.

Resposta: `hel...`

## 4. Casa dos guardas e acesso ao sistema

O bilhete do FTP indica o armário escondido. Destranque a página com a chave do capacete, examine seus links e código fonte e recupere os documentos que explicam o acesso SSH. As pistas de usuário e senha estão separadas; leia ambas antes de tentar o login. Na sessão SSH, procure a prova do usuário e enumere permissões com `sudo -l`, arquivos em `/home` e scripts acessíveis. Siga a relação entre o usuário comprometido e o processo autorizado para alcançar a prova de root; confirme cada mudança com `id`.

### Tarefa 4, pergunta 1 - usuário SSH

No armário destrancado, leia os documentos e o HTML das páginas ligadas a ele. Um documento informa a conta de acesso ao sistema; anote-a e confirme sua existência ao tentar SSH.

Resposta: `umb...`

### Tarefa 4, pergunta 2 - senha SSH

Localize a pista de senha em outro documento do armário e combine-a com o usuário anterior. Valide o par com `ssh <USUARIO>@<IP>` antes de registrar a senha.

Resposta: `T_v...`

### Tarefa 4, pergunta 3 - líder STARS Bravo

Leia as anotações da casa dos guardas que descrevem as equipes STARS. A entrada referente à equipe Bravo nomeia seu líder; copie a grafia da própria anotação.

Resposta: `Enr...`

### Tarefa 5, pergunta 1 - localização de Chris

Após o login SSH, procure mensagens e arquivos de história com `find /home -maxdepth 3 -type f 2>/dev/null`. Leia a anotação sobre Chris e copie o local mencionado.

Resposta: `jai...`

### Tarefa 5, pergunta 2 - traidor

No mesmo conjunto de anotações, compare os relatos dos personagens e identifique o nome associado à traição. Confira a pista antes de testar a próxima credencial.

Resposta: `wea...`

### Tarefa 5, pergunta 3 - senha do traidor

Examine os arquivos acessíveis da conta SSH, especialmente backups e mensagens, para encontrar a senha do personagem identificado. Confirme-a com a mudança de conta permitida no laboratório.

Resposta: `sta...`

### Tarefa 5, pergunta 4 - forma definitiva

Na conta obtida, leia os arquivos ligados ao experimento e ao personagem. O texto nomeia sua forma definitiva; registre a palavra como aparece.

Resposta: `Tyr...`

### Tarefa 5, pergunta 5 - flag root

Execute `sudo -l`, examine os scripts que a conta pode modificar ou executar e siga o caminho de elevação indicado pelas permissões. Confirme `id` como root e leia a prova final em `/root`; não confunda a palavra de história anterior com a flag.

Resposta: `3c5...`

Responda às perguntas conforme coleta as provas, confira 100%, termine a Lab Machine e exclua imagens, ZIP, textos e artefatos temporários baixados para a análise.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
