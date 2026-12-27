# Adventure Time

Sala: [Adventure Time](https://tryhackme.com/room/adventuretime) · Categoria: Challenge

## Preparação

Inicie a Lab Machine e enumere os serviços com `nmap -Pn -sC -sV -p- <IP>`. Baixe as imagens disponíveis no FTP, examine seus metadados com `exiftool` e inspecione o site HTTPS e seus caminhos. Anote as pistas antes de responder ao serviço na porta `31337` com `nc <IP> 31337`.

### Pergunta 1 - Content of flag1

Combine as pistas do FTP, dos metadados e do site para determinar a primeira palavra mágica. Envie-a ao serviço `31337`; ele devolve a conta e a senha iniciais. Entre com `ssh <USUARIO>@<IP>`, liste os arquivos da casa com `ls -la ~` e leia o arquivo de flag indicado ali com `cat <ARQUIVO_FLAG1>`. Transcreva o conteúdo integral, inclusive a pontuação.

Resposta: `try...`

### Pergunta 2 - Content of flag2

Na primeira conta, leia `mbox` e localize a mensagem e o arquivo cifrado que ela menciona. Resolva a palavra cifrada conforme a pista, apresente-a ao serviço `31337` para obter a senha de `marceline` e execute `su - marceline`. Liste a casa dessa usuária e leia sua flag com `cat <ARQUIVO_FLAG2>`; confirme que a mudança de usuário ocorreu com `whoami`.

Resposta: `try...`

### Pergunta 3 - Content of flag3

Na casa de `marceline`, examine o arquivo de segredo com `file` e `cat`. A sequência é escrita na linguagem esotérica **Spoon**; decodifique-a para obter a próxima palavra mágica. Envie essa palavra a `nc <IP> 31337`, use a senha retornada para entrar como `peppermint-butler` e leia a flag dessa conta. Confira a identidade com `whoami` antes de copiar o valor.

Resposta: `try...`

### Pergunta 4 - Content of flag4

Localize `butler-1.jpg` e as duas pistas de senha nos arquivos de `peppermint-butler`. Use `steghide extract -sf butler-1.jpg` com a primeira senha, examine o ZIP extraído com `unzip -l <ARQUIVO>.zip` e abra-o com a segunda senha. O diário contém um padrão parcial para a senha de `gunter`: monte uma lista curta de candidatos coerentes com esse padrão e teste somente essa conta. Após entrar no SSH de `gunter`, localize e leia a quarta flag.

Resposta: `try...`

### Pergunta 5 - Content of flag5

Na conta de `gunter`, enumere binários SUID com `find / -perm -4000 -type f 2>/dev/null` e verifique `exim -bV`. A versão Exim 4.90_1 e o SMTP local em `127.0.0.1:60000` apontam à CVE-2019-10149; adapte uma prova de conceito à porta observada e confirme `id` após executá-la no laboratório. Com acesso root, procure o arquivo do projeto BMO (`find / -iname '*bmo*' 2>/dev/null`) e leia nele o código de reinicialização pedido como quinta resposta. Encerre a máquina e apague os arquivos temporários de esteganografia e a lista de candidatos.

Resposta: `try...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
