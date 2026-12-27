# Easy Peasy

[Sala na TryHackMe](https://tryhackme.com/room/easypeasyctf) · Challenge · Enumeração web, cifras, esteganografia e cron

## Portas e primeiras flags

Inicie apenas a Lab Machine e use a Kali local conectada à VPN da mesma região. Faça uma varredura de todas as portas, pois há um serviço web em porta alta:

```bash
IP=<IP_DA_SALA>
nmap -Pn -sV -p- "$IP"
```

### Pergunta 1 - Quantas portas abertas?

Conte as linhas `open` da varredura completa `-p-`. Inclua a porta alta do segundo servidor HTTP.

Resposta: `...`

### Pergunta 2 - Versão do nginx

Na saída Nmap, localize o serviço nginx e copie sua versão. Confira o cabeçalho `Server` de sua página com `curl -I http://<IP_DA_SALA>/`.

Resposta: `1.1...`

### Pergunta 3 - Serviço na porta mais alta

Encontre a maior porta aberta no mesmo scan e leia o produto HTTP identificado nela. Valide-o abrindo a página nessa porta.

Resposta: `Apa...`

Enumere diretórios nos dois servidores HTTP. No nginx, siga a rota oculta e examine o código-fonte da página final: um texto Base64 revela a primeira flag. Consulte também `robots.txt`; ele contém um hash cuja decodificação fornece a segunda flag. No servidor da porta alta, leia a página com atenção para encontrar a terceira flag e inspecione o HTML para localizar uma sequência em Base62 que indica outro diretório.

### Pergunta 4 - Flag 1

No nginx, enumere a rota oculta, abra o código-fonte da página final e copie a sequência Base64. Decodifique-a com `base64 -d`; a saída é a primeira flag.

Resposta: `fla...`

### Pergunta 5 - Flag 2

Leia `http://<IP_DA_SALA>/robots.txt`, identifique o hash publicado e decodifique-o no formato indicado pelo conteúdo. Copie a segunda flag resultante, sem confundi-la com o hash bruto.

Resposta: `fla...`

### Pergunta 6 - Flag 3

Abra o servidor HTTP na porta alta e inspecione o texto da página, inclusive elementos escondidos pelo estilo. Copie a terceira flag apresentada ali.

Resposta: `fla...`

### Pergunta 7 - Diretório oculto

No HTML do servidor da porta alta, extraia a sequência Base62 e decodifique-a. Abra a rota resultante para confirmar que contém um hash e uma imagem.

Resposta: `/n0...`

## Hash e imagem

O diretório decodificado contém um hash e uma imagem. Use a wordlist `easypeasy.txt` fornecida pela sala para testar o hash com o formato apropriado no John. A imagem contém um arquivo oculto; teste a mesma wordlist com `stegseek` e leia o texto extraído:

```bash
john --format=<FORMATO_IDENTIFICADO> --wordlist=easypeasy.txt hash.txt
stegseek <IMAGEM> easypeasy.txt
```

### Pergunta 8 - Senha encontrada na enumeração

Identifique o formato do hash no diretório oculto e teste-o com `john --format=<FORMATO_IDENTIFICADO> --wordlist=easypeasy.txt hash.txt`. Leia a senha com `john --show` e valide-a no contexto indicado pela página.

Resposta: `myp...`

O texto extraído informa o usuário SSH e uma senha representada em binário. Converta os grupos de oito bits em caracteres ASCII, preservando a ordem, antes de entrar por SSH.

### Pergunta 9 - Senha SSH

Leia o arquivo extraído por `stegseek`, separe os grupos de oito bits da senha binária e converta cada grupo para ASCII. Teste o resultado no SSH com o usuário mostrado no mesmo arquivo.

Resposta: `ico...`

## Usuário e root

Na conta SSH, leia `user.txt` e examine tarefas agendadas com `crontab -l`, `/etc/crontab` e permissões dos scripts invocados. Uma tarefa executada como root chama um script que o usuário inicial consegue modificar. Faça uma alteração mínima no script **somente no laboratório**, espere a próxima execução e confirme o resultado lendo `root.txt`. Reverta o conteúdo se continuar usando a máquina para outras análises.

### Pergunta 10 - Flag de usuário

Após autenticar no SSH, confirme a conta com `whoami` e leia `cat ~/user.txt`. Copie a flag inteira do arquivo.

Resposta: `fla...`

### Pergunta 11 - Flag root

Confirme no `crontab` qual script gravável é executado como root. Faça a alteração temporária no laboratório para tornar o conteúdo de `root.txt` acessível, aguarde a execução e leia o arquivo. Confirme que a flag veio do contexto root e reverta a alteração.

Resposta: `fla...`

Envie as respostas individualmente, confirme 100%, encerre a Lab Machine e remova downloads temporários.

## Referência complementar

- [Análise de Easy Peasy no aldeid](https://www.aldeid.com/wiki/TryHackMe-Easy-Peasy) — cobre os caminhos web, a imagem e a tarefa cron.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
