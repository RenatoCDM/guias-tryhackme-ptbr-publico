# Poster

[Sala na TryHackMe](https://tryhackme.com/room/poster) · Challenge · PostgreSQL, Metasploit e credenciais reutilizadas

## Pergunta 1 - SGBD instalado

Inicie a Lab Machine e use a Kali local pela VPN. Varra `nmap -Pn -sC -sV -p- <IP>` e leia o nome do SGBD exposto na coluna de serviço.

Resposta: `pos...`

## Pergunta 2 - Porta do SGBD

Na mesma linha do Nmap, anote o número da porta TCP do banco, sem o sufixo `/tcp`.

Resposta: `5...`

## Pergunta 3 - Introdução aos módulos Metasploit

Leia a introdução ao Metasploit na tarefa e abra `msfconsole` para explorar os módulos. Marque a pergunta informativa.

Resposta: sem entrada; clique em **Check**.

## Pergunta 4 - Módulo de enumeração de credenciais

No `msfconsole`, pesquise módulos PostgreSQL de login. Use `search postgres_login` ou filtre os resultados de `search postgres` por função, e copie o caminho completo do módulo de scanner usado para testar credenciais:

```text
search postgres
use <MODULO_DE_LOGIN_ENCONTRADO>
set RHOSTS <IP_DA_SALA>
run
```

Resposta: `aux...`

## Pergunta 5 - Credenciais encontradas

No módulo de login, ajuste `RHOSTS`, execute `run` e procure a linha de autenticação aceita. Una usuário e senha com `:`, sem copiar o prefixo de log do Metasploit.

Resposta: `pos...`

## Pergunta 6 - Módulo de execução SQL

Pesquise `search postgres_sql` no Metasploit e selecione o módulo administrativo que executa consultas SQL autenticadas. Copie seu caminho completo.

Resposta: `aux...`

## Pergunta 7 - Versão PostgreSQL

Nesse módulo, configure a credencial encontrada e execute `select version()`. Leia a versão numérica no início da resposta do banco, sem a cadeia de sistema operacional.

Resposta: `9.5...`

## Pergunta 8 - Módulo de dump de hashes

Procure `search postgres_hashdump` e confira a descrição do módulo scanner que extrai hashes de usuários do PostgreSQL. O caminho completo é a resposta.

Resposta: `aux...`

## Pergunta 9 - Quantidade de hashes

Execute esse módulo com o IP e a credencial aceitos. Conte somente as linhas de usuários com hash retornadas, sem incluir cabeçalhos e mensagens de status.

Resposta: `...`

## Pergunta 10 - Módulo de leitura de arquivos

Pesquise `search postgres_readfile`, configure a conta autenticada e teste a leitura de `/etc/passwd`. O caminho completo do módulo usado é o valor pedido.

Resposta: `aux...`

## Pergunta 11 - Módulo de execução de comandos

Procure o módulo de exploração cujo nome descreve `COPY FROM PROGRAM` e configure `RHOSTS`, credenciais e `LHOST` para o IP da interface VPN da Kali. Se o módulo falhar ao criar tabela temporária, altere a opção `TABLENAME` para um nome ainda não existente e execute novamente.

Resposta: `exp...`

## Pergunta 12 - user.txt

O shell inicial é da conta PostgreSQL. Faça `id` e `ls -la /home`; o arquivo de usuário pertence a outra conta. Procure a configuração web com `find /var/www/html -type f -iname '*config*.php' 2>/dev/null` e leia nela as credenciais de banco. Teste a senha encontrada com `su <USUARIO_DONO_DE_USER_TXT>`, confirme `id` e então leia `~/user.txt`.

Resposta: `THM{pos...}`

## Pergunta 13 - root.txt

Na conta que abriu `user.txt`, execute `sudo -l` e confira que a regra permite executar comandos como root. Use `sudo cat /root/root.txt` para ler a segunda flag; se o `sudo` pedir senha, use a senha dessa conta recuperada na etapa anterior.

Envie os caminhos completos dos módulos sem abreviar, confirme 100% na sala e encerre a Lab Machine.

Resposta: `THM{c0n...}`

## Arquivos auxiliares

Este guia não requer arquivos auxiliares; os comandos estão no próprio texto.
