# tomghost

Sala: [tomghost](https://tryhackme.com/room/tomghost) · Categoria: Challenge

1. Inicie a Lab Machine e use a Kali local conectada à VPN. Enumere todas as portas com `nmap -sC -sV -p- IP`. Observe o Tomcat em HTTP e o conector AJP na porta 8009.
2. Pesquise a versão do Tomcat e a CVE-2020-1938 (*Ghostcat*). Use um cliente AJP compatível para testar a leitura de `WEB-INF/web.xml` pelo conector. Examine o XML à procura de credenciais embutidas.
3. Acesse a conta encontrada por SSH. Procure `user.txt` em `/home` e, no diretório do usuário inicial, examine os arquivos `credential.pgp` e `tryhackme.asc`.
4. Transfira cópias desses dois arquivos para a Kali. Extraia o hash da chave privada com `gpg2john tryhackme.asc > chave.hash` e teste a frase secreta com `john --wordlist=/usr/share/wordlists/rockyou.txt chave.hash`. Importe a chave com `gpg --import tryhackme.asc` e decifre `credential.pgp` para obter a conta seguinte.
5. Entre como o segundo usuário e execute `sudo -l`. A permissão de `/usr/bin/zip` permite usar o teste de integridade com um comando de descompactação controlado. Consulte a técnica `sudo` de `zip` no GTFOBins; uma forma para o laboratório é `sudo zip /tmp/teste.zip /etc/hosts -T -TT 'sh #'`. Confirme `id` antes de ler `/root/root.txt`.
6. Encerre a Lab Machine, apague os arquivos de chave e hash temporários e não deixe as credenciais em histórico de shell.

## Perguntas e respostas mascaradas

| Tarefa | # | Pergunta | Resposta mascarada |
| --- | --- | --- | --- |
| - | 1 | `user.txt` | `THM{Gho...}` |
| - | 2 | `root.txt` | `THM{Z1P...}` |

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
