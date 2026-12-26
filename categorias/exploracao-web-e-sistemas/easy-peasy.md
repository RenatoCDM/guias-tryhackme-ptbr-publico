# Easy Peasy

[Sala na TryHackMe](https://tryhackme.com/room/easypeasyctf) · Challenge · Enumeração web, cifras, esteganografia e cron

## Portas e primeiras flags

Inicie apenas a Lab Machine e use a Kali local conectada à VPN da mesma região. Faça uma varredura de todas as portas, pois há um serviço web em porta alta:

```bash
IP=<IP_DA_SALA>
nmap -Pn -sV -p- "$IP"
```

Enumere diretórios nos dois servidores HTTP. No nginx, siga a rota oculta e examine o código-fonte da página final: um texto Base64 revela a primeira flag. Consulte também `robots.txt`; ele contém um hash cuja decodificação fornece a segunda flag. No servidor da porta alta, leia a página com atenção para encontrar a terceira flag e inspecione o HTML para localizar uma sequência em Base62 que indica outro diretório.

## Hash e imagem

O diretório decodificado contém um hash e uma imagem. Use a wordlist `easypeasy.txt` fornecida pela sala para testar o hash com o formato apropriado no John. A imagem contém um arquivo oculto; teste a mesma wordlist com `stegseek` e leia o texto extraído:

```bash
john --format=<FORMATO_IDENTIFICADO> --wordlist=easypeasy.txt hash.txt
stegseek <IMAGEM> easypeasy.txt
```

O texto extraído informa o usuário SSH e uma senha representada em binário. Converta os grupos de oito bits em caracteres ASCII, preservando a ordem, antes de entrar por SSH.

## Usuário e root

Na conta SSH, leia `user.txt` e examine tarefas agendadas com `crontab -l`, `/etc/crontab` e permissões dos scripts invocados. Uma tarefa executada como root chama um script que o usuário inicial consegue modificar. Faça uma alteração mínima no script **somente no laboratório**, espere a próxima execução e confirme o resultado lendo `root.txt`. Reverta o conteúdo se continuar usando a máquina para outras análises.

Envie as respostas individualmente, confirme 100%, encerre a Lab Machine e remova downloads temporários.

## Referência complementar

- [Análise de Easy Peasy no aldeid](https://www.aldeid.com/wiki/TryHackMe-Easy-Peasy) — cobre os caminhos web, a imagem e a tarefa cron.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | Quantas portas abertas? | `...` |
| - | 2 | Versão do nginx | `1.1...` |
| - | 3 | Serviço na porta mais alta | `Apa...` |
| - | 4 | Flag 1 | `fla...` |
| - | 5 | Flag 2 | `fla...` |
| - | 6 | Flag 3 | `fla...` |
| - | 7 | Diretório oculto | `/n0...` |
| - | 8 | Senha encontrada na enumeração | `myp...` |
| - | 9 | Senha SSH | `ico...` |
| - | 10 | Flag de usuário | `fla...` |
| - | 11 | Flag root | `fla...` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
