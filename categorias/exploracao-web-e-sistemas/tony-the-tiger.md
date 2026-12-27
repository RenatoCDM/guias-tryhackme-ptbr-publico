# Tony the Tiger

Sala: [Tony the Tiger](https://tryhackme.com/room/tonythetiger) · Categoria: Challenge

## Tarefa 1 - Deploy!

Inicie a Lab Machine e confirme que a Kali local alcança o IP pela VPN. Marque a etapa de implantação.

Resposta: sem entrada; clique em **Check**.

## Tarefa 2 - LAMP

Leia a explicação introdutória da tarefa sobre o conjunto Linux, servidor web, banco e linguagem de aplicação. A sigla solicitada é formada pelas iniciais dessas quatro camadas.

Resposta: `l...`

## Tarefa 2 - Sigla de negação de serviço

Na mesma introdução, identifique o termo inglês para ataque que torna um serviço indisponível e use sua sigla, preservando maiúsculas e minúsculas.

Resposta: `D...`

## Tarefa 2 - Representação serializada

Leia a definição de serialização na tarefa: um objeto é convertido em uma sequência transmissível de bytes. Envie o termo inglês usado para essa representação.

Resposta: `byt...`

## Tarefa 3 - Servidor/engine JSP

Varra os serviços com `nmap -sC -sV -p- IP` e examine o banner HTTP do servidor Java. Copie o nome completo da engine JSP e sua versão mostrados pelo serviço.

Resposta: `Apa...`

## Tarefa 3 - Plataforma Java

No mesmo reconhecimento, abra a interface web e identifique a plataforma de aplicação Java exibida no cabeçalho ou nas páginas de administração. Não confunda a plataforma com a engine JSP da pergunta anterior.

Resposta: `JBo...`

## Tarefa 4 - Flag de Tony

Siga a referência a *Frosted Flakes* no site, baixe a imagem indicada e examine `file`, `exiftool` e `strings`. Procure a flag nas sequências legíveis do arquivo.

Resposta: `THM{Ton...}`

## Tarefa 5 - Exploit!

Confira a versão do JBoss e a CVE-2015-7501. Leia o código de exemplo da tarefa, ajuste o callback para o IP da Kali e confirme execução no laboratório com um listener. Após validar a etapa de exploração, marque a pergunta informativa.

Resposta: sem entrada; clique em **Check**.

## Tarefa 6 - Flag de JBoss

Na shell obtida pela desserialização, enumere `/home` e arquivos ocultos. A pista no diretório de `jboss` permite acessar essa conta; localize e leia a flag de usuário em seu diretório pessoal.

Resposta: `THM{50c...}`

## Tarefa 7 - Senha final

Execute `sudo -l`. A regra de `find` permite uma shell privilegiada com `sudo find . -exec /bin/sh \; -quit`. Confirme `id`, leia o arquivo final em `/root`, decodifique o conteúdo em Base64 e identifique o hash. Teste-o com John e uma lista local; a senha recuperada é a resposta.

Resposta: `zxc...`

## Tarefa 8 - Final Remarks

Depois de conferir as respostas e encerrar a Lab Machine, marque a tarefa final.

Resposta: sem entrada; clique em **Check**.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
