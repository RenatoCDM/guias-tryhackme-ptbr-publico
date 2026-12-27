# Lunizz CTF

Sala: [Lunizz CTF](https://tryhackme.com/room/lunizzctfnd) · Categoria: Challenge

## Entrada pela aplicação

### Pergunta 1 - arquivo esquecido

Inicie a Lab Machine e enumere portas e diretórios web com `nmap -Pn -sV -p- <IP>` e `gobuster dir -u http://<IP>/ -w <LISTA>`. Localize o executor de comandos na porta `5000` e o arquivo de texto esquecido que informa as credenciais do MySQL. Copie o nome do arquivo, com a extensão pedida.

Resposta: `CTF...`

### Pergunta 2 - coluna de execução

Entre no MySQL com o usuário do arquivo, liste os bancos e examine a tabela `runcheck` de `runornot` com `DESCRIBE runornot.runcheck`. A coluna que habilita ou bloqueia a execução é a resposta. Atualize-a no laboratório e confirme que o executor web passou a aceitar comandos.

Resposta: `r...`

### Pergunta 3 - diretório similar a `/proc`

Depois de obter a shell como `www-data`, execute `ls -la /` e identifique o diretório cujo nome se parece com `/proc`, mas não é o diretório virtual padrão. Leia o script Python nele para prosseguir à credencial de Adam.

Resposta: `pro...`

## Contas locais

O script Python mostra a transformação da senha por Base64 e bcrypt. Teste candidatos de uma lista local aplicando Base64 antes de `bcrypt.checkpw`; use a senha encontrada para acessar a conta de Adam.

### Pergunta 4 - pista das luzes

Procure arquivos ocultos no Desktop de Adam. A nota destinada a Mason contém um link do Google Maps e uma pista sobre luzes. Examine o local do mapa e identifique o fenômeno mencionado; confirme a expressão como senha ao entrar na conta de Mason.

Resposta: `Nor...`

### Pergunta 5 - flag do usuário

Na conta de Mason, confirme `whoami` e leia `cat ~/user.txt`. Copie a flag integral do arquivo.

Resposta: `thm...`

### Pergunta 6 - flag de root

Inspecione os serviços locais e processos privilegiados. O serviço PHP em `127.0.0.1:8080` aceita `password` e `cmdtype`. Use a senha da pista anterior e o comando `passwd` para definir uma senha conhecida para root. Entre com `su -`, confirme `id` e leia `/root/r00t.txt`. Encerre a Lab Machine.

Resposta: `thm...`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
