# Boiler CTF

[Sala na TryHackMe](https://tryhackme.com/room/boilerctf2) · Challenge · FTP anônimo, CMS, SSH e SUID

Inicie somente a Lab Machine e conecte a Kali local pela VPN. Varra todas as portas com `nmap -Pn -sC -sV -p- <IP>`, pois o SSH usa uma porta alta.

### Tarefa 1, pergunta 1 - extensão após login anônimo

Entre no FTP como `anonymous`, execute `ls -la` para localizar o arquivo oculto e baixe-o com `get <ARQUIVO>`. A resposta é a extensão após o último ponto do nome, não o conteúdo que traz despistes.

Resposta: `t...`

### Tarefa 1, pergunta 2 - serviço na porta mais alta

Ordene as portas abertas na saída do Nmap e examine a linha com o maior número. Copie o nome do serviço identificado ali; anote também a porta para o login posterior.

Resposta: `s...`

### Tarefa 1, pergunta 3 - serviço na porta 10000

Inspecione a linha da porta 10000 no Nmap e abra `http://<IP>:10000/` para confirmar o produto exibido pelo serviço.

Resposta: `Web...`

### Tarefa 1, pergunta 4 - serviço explorável?

Compare a versão observada na porta 10000 com os pré-requisitos de exploração do produto. Teste somente se a versão e a configuração corresponderem; a resposta desta instância é negativa.

Resposta: `n...`

## CMS e shell inicial

### Tarefa 1, pergunta 5 - CMS acessível

Enumere diretórios no HTTP da porta 80 com `gobuster dir -u http://<IP>/ -w /usr/share/wordlists/dirb/common.txt`. Abra o caminho do CMS e leia seu rodapé ou página de administração para identificar o produto.

Resposta: `Joo...`

### Tarefa 1, pergunta 6 - continuar enumeração

Aprofunde a busca em componentes e diretórios de teste do CMS; o alvo útil não fica na página inicial. Confirme a etapa na sala após identificar o componente.

Resposta: Sem resposta; clique em **Check**.

### Tarefa 1, pergunta 7 - arquivo interessante

O componente vulnerável permite execução de comandos. Valide com `id` no laboratório, liste os arquivos acessíveis no diretório de teste e localize o log que contém credenciais. Copie o nome desse arquivo para a resposta e use o usuário encontrado para entrar por SSH na porta alta identificada.

Resposta: `log...`

### Tarefa 2, pergunta 1 - arquivo com senha do outro usuário

No shell SSH, examine os scripts e arquivos na casa da primeira conta (`find ~ -maxdepth 2 -type f`). Um script periódico contém a senha de outra conta. Copie o nome base do script, confirme a senha com `su - <OUTRO_USUARIO>` e então prossiga.

Resposta: `bac...`

### Tarefa 2, pergunta 2 - user.txt

Após a troca de conta, execute `whoami` e leia `cat ~/user.txt`. Copie o texto integral, incluindo sua pontuação final.

Resposta: `You...`

## Elevação de privilégios

### Tarefa 2, pergunta 3 - recurso explorado para obter root

Execute `sudo -l`, mas continue a enumeração se a regra não for útil. Liste binários SUID com `find / -perm -4000 -type f 2>/dev/null`. Identifique a cópia SUID do utilitário capaz de executar `/bin/sh -p` com `-exec`.

Resposta: `f...`

### Tarefa 2, pergunta 4 - root.txt

Use a cópia SUID identificada com `-exec /bin/sh -p`, confirme `id` como root e leia `cat /root/root.txt`. A resposta final é uma frase, não uma flag no formato `THM{...}`.

Resposta: `It ...`

Envie somente os valores encontrados no laboratório e encerre a Lab Machine. O guia não inclui respostas prontas.

## Referência complementar

- [Análise de Boiler CTF](https://medium.com/@rayenhafsawy/boiler-ctf-tryhackme-walkthrough-1b00d72a6ff2) — cadeia FTP, CMS, credenciais e SUID.

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
